'use strict';

function initializePreview(document) {
  const find = id => document.getElementById(id);
  const {title, source, voice, scenes, timings} = JSON.parse(find('preview-data').textContent);
  const blocked = timings.filter(item => !item.fits).length;
  const audio = find('audio');
  const two = value => String(value).padStart(2, '0');
  find('title').textContent = title;
  find('source').textContent = 'Saved output · ' + source;
  find('voice').textContent = voice;
  find('summary').className = blocked ? 'warn' : 'accent';
  find('summary').textContent = blocked ? (blocked === 1 ? '1 line needs editing' : blocked + ' lines need editing') : 'All ' + scenes.length + ' lines fit';
  find('help').textContent = timings[0].max_speech_seconds.toFixed(2) + ' s per line. ' + (blocked
    ? 'Select a scene to hear its raw clip. Fix the flagged lines before rendering.'
    : 'Play the narration or select a scene to jump to its start.');
  let current = -1;
  const buttons = scenes.map((scene, index) => {
    const timing = timings[index];
    const button = document.createElement('button');
    const number = document.createElement('span');
    number.className = 'number';
    number.textContent = two(index + 1);
    const name = document.createElement('strong');
    name.textContent = scene.title.join(' ');
    const duration = document.createElement('span');
    duration.className = 'timing ' + (timing.fits ? 'accent' : 'warn');
    duration.textContent = (timing.fits ? '' : 'Fix · ') + timing.speech_label + ' s';
    const bar = document.createElement('span');
    bar.className = 'bar';
    const fill = document.createElement('i');
    fill.style.width = Math.min(100, timing.speech_seconds / timing.max_speech_seconds * 100) + '%';
    bar.append(fill);
    duration.append(bar);
    button.append(number, name, duration);
    button.addEventListener('click', () => {
      show(index);
      audio.currentTime = blocked ? 0 : scene.start;
    });
    find('scenes').append(button);
    return button;
  });
  function show(index) {
    if (current === index) return;
    current = index;
    const scene = scenes[index];
    buttons.forEach((button, i) => button.setAttribute('aria-current', String(index === i)));
    find('frame').src = find('full').href = 'frames/scene-' + two(index + 1) + '.png';
    find('frame').alt = 'Open scene ' + (index + 1) + ' at full size. ' + scene.title.join(' ');
    find('position').textContent = 'Scene ' + two(index + 1) + ' / ' + scene.kind;
    find('line').textContent = scene.narration;
    if (blocked) {
      find('error').textContent = '';
      audio.src = 'audio/voice-' + two(index) + '.wav';
    }
  }
  audio.addEventListener('error', () => { find('error').textContent = 'Audio unavailable. Check the WAV files in this preview.'; });
  if (!blocked) {
    audio.src = 'audio/narration.wav';
    audio.addEventListener('timeupdate', () => {
      const index = scenes.findIndex(scene => audio.currentTime < scene.end);
      show(index < 0 ? scenes.length - 1 : index);
    });
  }
  show(0);
}

if (typeof module !== 'undefined' && module.exports) module.exports = {initializePreview};
