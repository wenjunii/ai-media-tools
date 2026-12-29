const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {centeredCrop, initializeComparison} = require('../pc_demo/compare-player.js');

function editor() {
  const template = fs.readFileSync(path.join(__dirname, '../pc_demo/compare-template.html'), 'utf8');
  const page = Object.fromEntries(Array.from(template.matchAll(/ id="([^"]+)"/g), match => [match[1], {
    style: {setProperty(key, value) { this[key] = value; }}, events: {},
    setAttribute(key, value) { this[key] = value; },
    addEventListener(name, handler) { this.events[name] = handler; }
  }]));
  const selection = {compare: [0, 0, 200], limitation: [100, 50, 100], source_run_id: 'fixture',
    input_sha256: 'a', output_sha256: 'b'};
  const story = {detail_crops: selection, title: 'Test'};
  const link = {click() { this.clicked = true; }};
  page.map.getBoundingClientRect = () => ({top: 20, left: 10, width: 200, height: 100});
  page.map.setPointerCapture = id => { page.map.pointer = id; };
  page.map.hasPointerCapture = id => id === page.map.pointer;
  initializeComparison({getElementById: id => page[id], createElement: () => link},
    {story, run: 'fixture', width: 800, height: 400, filename: 'test.local.json'});
  return {page, selection, story, link};
}

test('both views share exact geometry at the edges of portrait and landscape artwork', () => {
  assert.deepEqual(centeredCrop(400, 800, 1000, 700, 125), [275, 638, 125]);
  assert.deepEqual(centeredCrop(800, 400, -10, 500, 400), [0, 0, 400]);
  const {page, selection} = editor();
  page.map.events.pointerdown({button: 0, pointerId: 2, clientX: 160, clientY: 70});
  assert.deepEqual(selection.compare, [500, 100, 200]);
  assert.equal(page.box.style.left, '62.5%');
  assert.equal(page.box.style.top, '25%');
  for (const img of [page.before, page.after]) {
    assert.equal(img.style.left, '-250%');
    assert.equal(img.style.top, '-50%');
    assert.equal(img.style.width, '400%');
  }
  page.map.events.pointermove({pointerId: 3, clientX: 0, clientY: 0});
  assert.deepEqual(selection.compare, [500, 100, 200]);
  page.map.events.pointermove({pointerId: 2, clientX: 500, clientY: 700});
  assert.deepEqual(selection.compare, [600, 200, 200]);
});

test('resize and reset affect only the selected scene, and the divider is view-only', () => {
  const {page, selection} = editor();
  page.map.events.keydown({key: 'ArrowRight', shiftKey: true, preventDefault() {}});
  assert.deepEqual(selection.compare, [10, 0, 200]);
  page.limitation.events.click();
  page.size.value = '80';
  page.size.events.input();
  assert.deepEqual(selection.limitation, [110, 60, 80]);
  page.map.events.keydown({key: 'ArrowUp', preventDefault() {}});
  assert.deepEqual(selection.limitation, [110, 59, 80]);
  page.split.value = '0';
  page.split.events.input();
  assert.equal(page.viewer.style['--split'], '0%');
  assert.deepEqual(selection.limitation, [110, 59, 80]);
  page.reset.events.click();
  assert.deepEqual(selection.limitation, [100, 50, 100]);
  assert.deepEqual(selection.compare, [10, 0, 200]);
});

test('a long zoom gesture does not drift or lose the center after touching an edge', () => {
  const {page, selection} = editor();
  for (let size = 200; size >= 80; size--) {
    page.size.value = String(size);
    page.size.events.input();
  }
  assert.deepEqual(selection.compare, [60, 60, 80]);
  for (const size of [400, 200, 80]) {
    page.size.value = String(size);
    page.size.events.input();
  }
  assert.deepEqual(selection.compare, [60, 60, 80]);
});

test('download keeps the script, both selections, the run ID and both source hashes', async () => {
  const {page, story, link} = editor();
  const {resolveObjectURL} = require('node:buffer');
  page.size.value = '160';
  page.size.events.input();
  page.save.events.click();
  assert.equal(link.download, 'test.local.json');
  assert.equal(link.clicked, true);
  const saved = JSON.parse(await resolveObjectURL(link.href).text());
  assert.deepEqual(saved, story);
  assert.deepEqual(saved.detail_crops, {compare: [20, 20, 160], limitation: [100, 50, 100],
    source_run_id: 'fixture', input_sha256: 'a', output_sha256: 'b'});
});
