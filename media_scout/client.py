"""Bounded public-source reads. Credentials stay in memory and on GitHub's host."""

import base64
import hashlib
from http.client import HTTPException, HTTPSConnection
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, HTTPSHandler, Request, build_opener

from .source_content import has_credential_material, redact_source_json
from .storage import write_json

MAX_RESPONSE_BYTES = 2_000_000


class SourceError(RuntimeError):
    pass


def _inline_content(metadata):
    if isinstance(metadata, dict) and metadata.get("encoding") == "base64":
        content = metadata.get("content")
        if isinstance(content, str):
            try:
                return base64.b64decode("".join(content.split()), validate=True)
            except ValueError:
                pass
    return None


def _verified_inline_document(metadata):
    raw = _inline_content(metadata)
    if raw is not None and len(raw) <= MAX_RESPONSE_BYTES and metadata.get("size") == len(raw):
        blob = b"blob " + str(len(raw)).encode() + b"\0" + raw
        if metadata.get("sha") == hashlib.sha1(blob).hexdigest():
            return raw
    return None


def _pinned_readme_ref(parsed):
    if not parsed.params and parsed.path.endswith("/readme") and re.fullmatch(r"ref=[0-9a-f]{40}", parsed.query):
        return parsed.query[4:]
    return None


def repository_cache_key(url):
    """Recognize the same disposable repository cache entries in reads and cleanup."""
    parsed = urlparse(url)
    if (parsed.scheme != "https" or parsed.netloc != "api.github.com" or parsed.fragment
            or not re.fullmatch(r"/repos/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
                                r"(?:/readme|/license|/releases|/commits)?", parsed.path)
            or (parsed.query not in {"", "per_page=1"} and not _pinned_readme_ref(parsed))):
        return None
    return hashlib.sha256(url.encode()).hexdigest()


def _complete_pinned_readme(parsed, ref, metadata):
    link = metadata.get("html_url") if isinstance(metadata, dict) else None
    repository = parsed.path.removeprefix("/repos/").removesuffix("/readme")
    prefix = f"https://github.com/{repository}/blob/{ref}/".lower()
    return (isinstance(link, str) and link.lower().startswith(prefix)
            and _verified_inline_document(metadata) is not None)


def _private_response(value, etag):
    if isinstance(value, dict) and value.get("private") is True:
        return True
    if has_credential_material(etag) or redact_source_json(value)[1]:
        return True
    # The Contents API can hide a README or license in a base64 JSON field.
    inline = _inline_content(value)
    return inline is not None and has_credential_material(inline.decode("utf-8", errors="replace"))


class SafeRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected and urlparse(req.full_url).netloc != urlparse(newurl).netloc:
            redirected.remove_header("Authorization")
            redirected.remove_header("If-none-match")
        return redirected


class _GitHubHTTPSHandler(HTTPSHandler):
    """Reuse one HTTPS connection for serial, direct GitHub repository reads."""

    def __init__(self, usage):
        super().__init__()
        self._connection = None
        self._usage = usage

    def https_open(self, request):
        if (request.host != "api.github.com" or request._tunnel_host
                or request.get_method() != "GET" or not request.selector.startswith("/repos/")):
            self.close()
            return super().https_open(request)
        if self._connection is None:
            self._connection = HTTPSConnection(request.host, timeout=request.timeout, context=self._context)
        connection = self._connection
        if connection.sock is not None:
            self._usage["github_connection_reuses"] += 1
        headers = dict(request.headers)
        headers.update(request.unredirected_hdrs)
        try:
            connection.request("GET", request.selector, headers=headers)
            response = connection.getresponse()
        except OSError as error:
            raise URLError(error) from error

        if response.status == 304:
            response.read()
        elif not 200 <= response.status < 300:
            # The opener still handles redirects and errors using these headers.
            # Discard the connection so an unread body cannot affect another read.
            response.close()
            self.close()
        response.url = request.full_url
        response.msg = response.reason
        return response

    def close(self):
        if self._connection is not None:
            self._connection.close()
            self._connection = None


class Client:
    def __init__(self, cache_dir=None, *, reuse_github_connection=False):
        self.token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not self.token and shutil.which("gh"):
            result = subprocess.run(["gh", "auth", "token", "--hostname", "github.com"],
                                    capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                self.token = result.stdout.strip()
        self.last_search = 0.0
        self.cache_dir = Path(cache_dir) if cache_dir is not None else None
        self.usage = {"network_requests": 0, "conditional_requests": 0,
                      "not_modified": 0, "downloaded_bytes": 0,
                      "inline_documents": 0, "cache_errors": 0,
                      "github_connection_reuses": 0, "cache_privacy_skips": 0,
                      "pinned_readme_reuses": 0}
        self._github_https = _GitHubHTTPSHandler(self.usage) if reuse_github_connection else None
        handlers = [SafeRedirect()]
        if self._github_https is not None:
            handlers.append(self._github_https)
        self.opener = build_opener(*handlers)

    def close(self):
        if self._github_https is not None:
            self._github_https.close()

    def _cache_path(self, url, json_response):
        # Discovery queries are always live. Cache only known repository reads;
        # never persist request headers, tokens, or arbitrary API URL parameters.
        if self.cache_dir is None or not json_response:
            return None
        key = repository_cache_key(url)
        return self.cache_dir / (key + ".json") if key else None

    def _cached(self, path, url):
        if path is None:
            return None
        try:
            with path.open("rb") as stream:
                stored = stream.read(3_000_001)
            if len(stored) > 3_000_000:
                raise ValueError("Oversize cache")
            entry = json.loads(stored)
            etag = entry["etag"]
            if (entry["version"] != 1 or entry["url"] != url or not isinstance(etag, str)
                    or not re.fullmatch(r'(?:W/)?"[\x21\x23-\x7e]{1,512}"', etag)):
                raise ValueError("Invalid cache metadata")
            raw = base64.b64decode(entry["body"], validate=True)
            if len(raw) > MAX_RESPONSE_BYTES or hashlib.sha256(raw).hexdigest() != entry["sha256"]:
                raise ValueError("Invalid cache body")
            # Check JSON before making a conditional request; a bad cache becomes
            # an ordinary live fetch, never a stale-data fallback.
            value = json.loads(raw.decode("utf-8", errors="replace"))
            if _private_response(value, etag):
                self.usage["cache_privacy_skips"] += 1
                return None
            # Housekeeping expires unused cache entries, not frequently reused
            # validators. This changes no evidence or freshness requirement.
            try:
                os.utime(path, None, follow_symlinks=False)
            except OSError:
                pass
            return etag, value
        except FileNotFoundError:
            return None
        except (OSError, ValueError, KeyError, TypeError):
            self.usage["cache_errors"] += 1
            return None

    def _save_cache(self, path, url, raw, value, etag):
        if path is None or not isinstance(etag, str) or not re.fullmatch(
                r'(?:W/)?"[\x21\x23-\x7e]{1,512}"', etag):
            return
        if _private_response(value, etag):
            self.usage["cache_privacy_skips"] += 1
            return
        try:
            write_json(path, {"version": 1, "url": url, "etag": etag,
                             "sha256": hashlib.sha256(raw).hexdigest(),
                             "body": base64.b64encode(raw).decode("ascii")})
        except OSError:
            # A cache is disposable; failure to save it does not invalidate the
            # live response that was just received.
            self.usage["cache_errors"] += 1

    def get(self, url, json_response=True, allow_missing=False):
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.username or parsed.password or parsed.hostname not in {
            "api.github.com", "raw.githubusercontent.com", "huggingface.co"
        }:
            raise SourceError("Collector only reads allowlisted HTTPS source hosts")
        headers = {"User-Agent": "AI-Media-Scout/0.1 (creator research)",
                   "Accept": "application/vnd.github+json" if parsed.hostname == "api.github.com" else "application/json"}
        cache_path = self._cache_path(url, json_response)
        cached = self._cached(cache_path, url)
        ref = _pinned_readme_ref(parsed) if cache_path else None
        if cached and ref:
            if _complete_pinned_readme(parsed, ref, cached[1]):
                self.usage["pinned_readme_reuses"] += 1
                return cached[1]
            cached = None
        if cached:
            headers["If-None-Match"] = cached[0]
            self.usage["conditional_requests"] += 1
        if parsed.hostname == "api.github.com":
            headers["X-GitHub-Api-Version"] = "2022-11-28"
            if self.token:
                headers["Authorization"] = "Bearer " + self.token
            if parsed.path.startswith("/search/"):
                interval = 2.2 if self.token else 6.2
                time.sleep(max(0, interval - (time.monotonic() - self.last_search)))
                self.last_search = time.monotonic()
        try:
            self.usage["network_requests"] += 1
            with self.opener.open(Request(url, headers=headers), timeout=20) as response:
                raw = response.read(MAX_RESPONSE_BYTES + 1)
                self.usage["downloaded_bytes"] += len(raw)
                if len(raw) > MAX_RESPONSE_BYTES:
                    raise SourceError("Source response exceeded the 2 MB collection limit")
                if getattr(response, "length", None):
                    raise SourceError("Source response ended before its declared length")
                value = raw.decode("utf-8", errors="replace")
                result = json.loads(value) if json_response else value
                # A redirected response's validator belongs to the other URL.
                if response.geturl() == url and (not ref or _complete_pinned_readme(parsed, ref, result)):
                    self._save_cache(cache_path, url, raw, result, response.headers.get("ETag"))
                return result
        except HTTPError as error:
            if error.code == 304 and cached and error.filename == url:
                self.usage["not_modified"] += 1
                return cached[1]
            if allow_missing and error.code == 404:
                return None
            raise SourceError(f"HTTP {error.code} from {parsed.hostname}{parsed.path}; source not collected") from None
        except SourceError:
            self.close()
            raise
        except (URLError, TimeoutError, ValueError, HTTPException, ConnectionError) as error:
            self.close()
            raise SourceError(f"Could not read {parsed.hostname}{parsed.path}: {type(error).__name__}") from None


def repository_document(client, metadata):
    """Use the complete Contents API body when its Git blob hash verifies."""
    raw = _verified_inline_document(metadata)
    if raw is not None:
        if hasattr(client, "usage"):
            client.usage["inline_documents"] += 1
        return raw.decode("utf-8", errors="replace")
    url = metadata.get("download_url")
    if not url:
        raise SourceError("Complete repository document was not available")
    return client.get(url, json_response=False)
