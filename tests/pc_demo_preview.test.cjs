// Exercise the checked-in player script with synthetic media events, without a browser or network.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..', 'pc_demo');
const template = fs.readFileSync(path.join(root, 'preview-template.html'), 'utf8');
const story = JSON.parse(fs.readFileSync(path.join(root, 'storyboard.json'), 'utf8'));
const script = new vm.Script(template.match(/<script>([\s\S]+?)<\/script>/)[1]);

function player(blocked = false) {
  const element = () => ({
    children: [], style: {}, events: {}, attributes: {},
    append(...items) { this.children.push(...items); },
    setAttribute(name, value) { this.attributes[name] = value; },
    addEventListener(event, handler) { this.events[event] = handler; }
  });
  const page = Object.fromEntries(Array.from(template.matchAll(/ id="([^"]+)"/g), m => [m[1], element()]));
  const timings = story.segments.map((scene, index) => {
    const fits = !blocked || index !== 2;
    return {fits, max_speech_seconds: 7.15, speech_seconds: fits ? 5 : 8, speech_label: fits ? '5.00' : '8.00'};
  });
  page['preview-data'].textContent = JSON.stringify({
    title: story.title, source: 'saved run', voice: 'Fixture voice', scenes: story.segments, timings
  });
  script.runInNewContext({document: {getElementById: id => page[id], createElement: element}});
  return page;
}

test('narration selects the right still and transcript at every boundary, including replay', () => {
  const page = player();
  assert.equal(page.audio.src, 'audio/narration.wav');
  assert.equal(page.summary.textContent, 'All 6 lines fit');
  assert.equal(page.scenes.children.length, 6);
  for (const time of [0, 7.49, 7.5, 15, 22.5, 30, 37.5, 45, 0]) {
    page.audio.currentTime = time;
    page.audio.events.timeupdate();
    const index = Math.min(Math.floor(time / 7.5), 5);
    assert.equal(page.frame.src, 'frames/scene-0' + (index + 1) + '.png');
    assert.equal(page.full.href, page.frame.src);
    assert.equal(page.line.textContent, story.segments[index].narration);
    assert.deepEqual(page.scenes.children.filter(b => b.attributes['aria-current'] === 'true'), [page.scenes.children[index]]);
  }
  page.scenes.children[3].events.click();
  assert.equal(page.audio.currentTime, 22.5);
  assert.match(page.position.textContent, /04 \/ process/);
});

test('blocked timing uses the selected raw clip and flags the offending line', () => {
  const page = player(true);
  assert.equal(page.summary.textContent, '1 line needs editing');
  assert.equal(page.audio.src, 'audio/voice-00.wav');
  assert.equal(page.audio.events.timeupdate, undefined);
  page.audio.events.error();
  assert.match(page.error.textContent, /Audio unavailable/);
  page.scenes.children[2].events.click();
  assert.equal(page.error.textContent, '');
  assert.equal(page.audio.src, 'audio/voice-02.wav');
  assert.equal(page.audio.currentTime, 0);
  assert.equal(page.scenes.children[2].children[2].textContent, 'Fix · 8.00 s');
  assert.equal(page.frame.src, 'frames/scene-03.png');
});
