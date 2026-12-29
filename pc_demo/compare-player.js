'use strict';

function centeredCrop(width, height, cx, cy, size) {
  const bound = (value, maximum) => Math.max(0, Math.min(Math.round(value), maximum));
  return [bound(cx - size / 2, width - size), bound(cy - size / 2, height - size), size];
}

function initializeComparison(doc, {story, run, width, height, filename}) {
  const el = id => doc.getElementById(id);
  const selection = story.detail_crops;
  const initial = {compare: selection.compare, limitation: selection.limitation};
  const center = ([x, y, side]) => [x + side / 2, y + side / 2];
  const centers = {compare: center(initial.compare), limitation: center(initial.limitation)};
  const map = el('map'), size = el('size'), split = el('split');
  const pct = (value, total) => (100 * value / total) + '%';
  let kind = 'compare';
  el('spec').textContent = width / 4 + ' × ' + height / 4 + '   →   ' + width + ' × ' + height + ' px';
  el('run').textContent = run;
  el('overview').src = el('after').src;
  map.style.width = Math.min(304, 190 * width / height) + 'px';
  size.max = Math.min(width, height);

  function draw() {
    const [x, y, side] = selection[kind];
    for (const name of ['compare', 'limitation']) {
      el(name).setAttribute('aria-pressed', String(kind === name));
    }
    size.value = side;
    el('sizeValue').textContent = side + ' × ' + side + ' px';
    el('position').textContent = 'X ' + x + '   /   Y ' + y;
    Object.assign(el('box').style, {left: pct(x, width), top: pct(y, height),
      width: pct(side, width), height: pct(side, height)});
    for (const id of ['before', 'after']) {
      Object.assign(el(id).style, {left: pct(-x, side), top: pct(-y, side), width: pct(width, side)});
    }
  }

  function move(cx, cy, side) {
    selection[kind] = centeredCrop(width, height, cx, cy, side);
    centers[kind] = center(selection[kind]);
    draw();
  }

  function point(event) {
    const rect = map.getBoundingClientRect();
    move((event.clientX - rect.left) / rect.width * width,
         (event.clientY - rect.top) / rect.height * height, selection[kind][2]);
  }
  map.addEventListener('pointerdown', event => {
    if (event.button !== 0) return;
    map.setPointerCapture(event.pointerId);
    point(event);
  });
  map.addEventListener('pointermove', event => {
    if (map.hasPointerCapture(event.pointerId)) point(event);
  });
  map.addEventListener('keydown', event => {
    const step = event.shiftKey ? 10 : 1;
    const delta = {ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step]}[event.key];
    if (!delta) return;
    event.preventDefault();
    const [x, y, side] = selection[kind];
    move(x + side / 2 + delta[0], y + side / 2 + delta[1], side);
  });
  size.addEventListener('input', () => {
    // Keep the same anchor through repeated odd/even sizes and edge clamping.
    selection[kind] = centeredCrop(width, height, ...centers[kind], Number(size.value));
    draw();
  });
  split.addEventListener('input', () => {
    el('viewer').style.setProperty('--split', split.value + '%');
    el('left').style.display = split.value < 28 ? 'none' : '';
    el('right').style.display = split.value > 62 ? 'none' : '';
    split.setAttribute('aria-valuetext', split.value + '% bicubic, ' + (100 - split.value) + '% Real-ESRGAN');
  });
  for (const name of ['compare', 'limitation']) {
    el(name).addEventListener('click', () => { kind = name; draw(); });
  }
  el('reset').addEventListener('click', () => {
    selection[kind] = initial[kind];
    centers[kind] = center(initial[kind]);
    draw();
  });
  el('save').addEventListener('click', () => {
    const file = new Blob([JSON.stringify(story, null, 2) + '\n'], {type: 'application/json'});
    const link = doc.createElement('a');
    link.href = URL.createObjectURL(file);
    link.download = filename;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
    el('notice').textContent = 'Use preview -Storyboard with the downloaded file. It remembers the source run shown below.';
  });
  draw();
}

if (typeof module !== 'undefined' && module.exports) module.exports = {centeredCrop, initializeComparison};
