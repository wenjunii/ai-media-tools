"""Remove credential-shaped material from public-source captures before writing."""

import re

_REDACTED = "[redacted credential-shaped value]"
_URL = re.compile(r"""https?://[^\s<>"'\x60)\]]+""", re.IGNORECASE)
_SIGNED_QUERY = re.compile(
    r"[?&](?:amp;)?"
    r"(?:x-(?:amz|goog)-(?:credential|signature|security-token)|awsaccesskeyid|"
    r"""access_token|api_key|client_secret|jwt|casa_token|pwd)=[^&\s<>"'\x60)\]]""",
    re.IGNORECASE,
)
_PRIVATE_KEY = re.compile(
    r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"
    r"[\s\S]*?(?:-----END (?:[A-Z]+ )?PRIVATE KEY-----|\Z)"
)
_TOKEN = re.compile(
    r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"sk-[A-Za-z0-9_-]{20,}|AIza[A-Za-z0-9_-]{35}|(?:AKIA|ASIA)[A-Z0-9]{16})\b"
)
_CREDENTIAL_NAME = r"(?:api_key|access_token|client_secret)"
_ASSIGNMENT = re.compile(
    rf"""((?:\b|(?<=_)){_CREDENTIAL_NAME}(?:\s*=|["']\s*:)\s*(?:\\?["'])?)"""
    r"[A-Za-z0-9_%+/=.-]{12,}",
    re.IGNORECASE,
)
_CREDENTIAL_FIELD = re.compile(rf"(?:[a-z0-9]+_)*{_CREDENTIAL_NAME}", re.IGNORECASE)

# Short share codes are meaningful only in context. Keep the label, Markdown
# and surrounding text. A label on its own line must not consume the next line.
def _code_pattern(label):
    return re.compile(
        rf"""((?:{label})[ \t]*["'\x60]?)"""
        r"(?!(?:example|none|null|password|placeholder)\b)"
        r"""[a-z0-9_-]{3,32}(?=$|[\s"'\x60<，。；,;!)\]]|\.(?!\w))""",
        re.IGNORECASE,
    )


_SHARE_CODE = _code_pattern(
    r"\b(?:extraction|download|file[ -]share|access) code[ \t]*[:：]"
    r"|(?:提取[码碼]|访问码|訪問碼|访问密码|訪問密碼)(?:[ \t]*[:：])?"
    r"|(?:密码|密碼)[ \t]*[:：]"
    r"|百度[网網][盘盤](?:\]\([^\s)]{1,512}\))?[ \t]*·"
    r"|pan\.baidu\.com/[^\s)]{1,512}\)[:：]"
)
# Match the provider context separately so it cannot swallow a preceding code.
_BAIDU_PASSWORD = _code_pattern(
    r"(?:baidu|百度网盘|百度網盤)[^\r\n]{0,120}?(?:password|passcode)[ \t]*[:：]"
)
# A demo login may be inline, or in a table with an optional URL column.
_DEMO_PASSWORD = re.compile(
    r"((?:\bDemo:[ \t]*\x60[^\s\x60]+@[^\s\x60]+\x60"
    r"|\bMinIO Console\b[^\r\n|]{0,80}\|(?:[^\r\n|]{0,512}\|)?[ \t]*\x60[^\s\x60]+\x60)"
    r"[ \t]*/[ \t]*\x60)[^\s\x60]+(?=\x60)",
    re.IGNORECASE,
)
_DEMO_OTP = re.compile(r"(\bOTP:[ \t]*\x60)\d{4,12}(?=\x60)", re.IGNORECASE)
_LABELED_VALUES = (_ASSIGNMENT, _SHARE_CODE, _BAIDU_PASSWORD, _DEMO_PASSWORD, _DEMO_OTP)


def _has_signed_query(url):
    start = url.find("?")
    return start >= 0 and _SIGNED_QUERY.search(url, start) is not None


def has_credential_material(text):
    if any(pattern.search(text) for pattern in (_PRIVATE_KEY, _TOKEN, *_LABELED_VALUES)):
        return True
    return bool(_SIGNED_QUERY.search(text) and any(
        _has_signed_query(match.group()) for match in _URL.finditer(text)
    ))


def require_clean_license(text):
    """Never use a masked copy as the complete software grant."""
    if _REDACTED in text or has_credential_material(text):
        raise ValueError("Software license contains credential-shaped or redacted text. Review a clean official grant.")


def redact_source_text(text):
    """Return the safe snapshot and its replacement count."""
    signed_links = 0

    def strip_signed_query(match):
        nonlocal signed_links
        url = match.group()
        if _has_signed_query(url):
            signed_links += 1
            return url.partition("?")[0]
        return url

    if _SIGNED_QUERY.search(text):
        text = _URL.sub(strip_signed_query, text)
    text, private_keys = _PRIVATE_KEY.subn(_REDACTED, text)
    text, tokens = _TOKEN.subn(_REDACTED, text)
    count = signed_links + private_keys + tokens
    for pattern in _LABELED_VALUES:
        text, replacements = pattern.subn(r"\1" + _REDACTED, text)
        count += replacements
    return text, count


def redact_source_json(value):
    """Clean strings within a provider response while keeping its structure."""
    if isinstance(value, str):
        return redact_source_text(value)
    if isinstance(value, list):
        result, count = [], 0
        for item in value:
            safe, removed = redact_source_json(item)
            result.append(safe)
            count += removed
        return result, count
    if isinstance(value, dict):
        result, count = {}, 0
        for key, item in value.items():
            if has_credential_material(key):
                count += 1
                continue
            if _CREDENTIAL_FIELD.fullmatch(key) and isinstance(item, str) and item and item != _REDACTED:
                result[key] = _REDACTED
                count += 1
                continue
            safe, removed = redact_source_json(item)
            result[key] = safe
            count += removed
        return result, count
    return value, 0
