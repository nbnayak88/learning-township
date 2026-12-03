
const key = course + '-v1';
const $ = id => document.getElementById(id);
const tasks = units.flatMap(u => u.tasks.map((_, i) => u.id + '-' + (i + 1)));
const colors = ['mint', 'yellow', 'pink'];
const blank = () => ({course, version:1, checked:[], notes:[]});
let state = blank();
function validate(data) {
  if (!data || data.course !== course || data.version !== 1 ||
      !Array.isArray(data.checked) || data.checked.length > tasks.length ||
      !data.checked.every(id => tasks.includes(id)) ||
      !Array.isArray(data.notes) || data.notes.length > 100 ||
      !data.notes.every(n => n && colors.includes(n.color) && typeof n.text === 'string' && n.text.length <= 5000)) {
    throw Error('Choose a valid backup for this checklist.');
  }
  return {...blank(), checked:[...new Set(data.checked)], notes:data.notes.map(({color,text}) => ({color,text}))};
}
try {
  const saved = localStorage.getItem(key);
  if (saved) state = validate(JSON.parse(saved));
} catch {
  $('storage').textContent = 'Saved progress could not be loaded. You can import a backup.';
}
function save() {
  try {
    localStorage.setItem(key, JSON.stringify(state));
    $('storage').textContent = '';
  } catch {
    $('storage').textContent = 'Browser storage is unavailable or full. Export a backup to keep this session’s changes.';
  }
}
const cards = units.map((u, index) => {
  $('unit').add(new Option(u.id + ' · ' + u.title, u.id));
  const card = document.createElement('details');
  card.className = 'unit';
  card.open = index === 0;
  card.innerHTML = '<summary><span></span><small class="meta"></small></summary><div class="tasks"></div><p class="evidence"></p>';
  card.querySelector('summary span').textContent = u.id + ' · ' + u.title;
  card.querySelector('.evidence').textContent = 'Evidence to capture — ' + u.evidence;
  u.tasks.forEach((task,i) => {
    const label = document.createElement('label');
    label.className = 'task';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.id = u.id + '-' + (i+1);
    cb.onchange = () => {
      state.checked = state.checked.filter(id => id !== cb.id);
      if (cb.checked) state.checked.push(cb.id);
      save();
      render();
    };
    label.append(cb, document.createTextNode(task));
    card.querySelector('.tasks').append(label);
  });
  $('units').append(card);
  return card;
});
const empty = document.createElement('p');
empty.textContent = 'No units match these filters.';
$('units').append(empty);
function render() {
  let complete = 0;
  let visible = 0;
  const search = $('search').value.trim().toLowerCase();
  units.forEach((u,i) => {
    const card = cards[i];
    const boxes = [...card.querySelectorAll('input')];
    boxes.forEach(cb => { cb.checked = state.checked.includes(cb.id); });
    const count = boxes.filter(cb => cb.checked).length;
    const status = count === boxes.length ? 'Complete' : count ? 'In progress' : 'Not started';
    complete += Number(status === 'Complete');
    card.querySelector('.meta').textContent = u.hours + ' hrs · ' + count + '/' + boxes.length + ' checkpoints · ' + u.roles.join(', ');
    card.hidden = Boolean(($('unit').value && $('unit').value !== u.id) ||
      ($('role').value && !u.roles.includes($('role').value)) ||
      ($('status').value && $('status').value !== status) ||
      (search && ![u.id,u.title,u.evidence,...u.tasks,...u.roles].join(' ').toLowerCase().includes(search)));
    visible += Number(!card.hidden);
    if (search && !card.hidden) card.open = true;
  });
  empty.hidden = visible > 0;
  $('counts').textContent = complete + '/' + units.length + ' units complete · ' + state.checked.length + '/' + tasks.length + ' checkpoints';
  $('progress').max = tasks.length;
  $('progress').value = state.checked.length;
}
$('filters').addEventListener('input', render);
$('expand').onclick = () => cards.filter(c => !c.hidden).forEach(c => c.open = true);
$('collapse').onclick = () => cards.filter(c => !c.hidden).forEach(c => c.open = false);
let printState;
addEventListener('beforeprint', () => {
  printState = cards.map(c => [c.open,c.hidden]);
  cards.forEach(c => { c.open = true; c.hidden = false; });
  empty.hidden = true;
});
addEventListener('afterprint', () => {
  if (printState) cards.forEach((c,i) => { [c.open,c.hidden] = printState[i]; });
  render();
});
$('print').onclick = () => window.print();
function renderNotes() {
  $('stickies').replaceChildren();
  $('add').disabled = state.notes.length >= 100;
  state.notes.forEach((note,i) => {
    const card = document.createElement('div');
    card.className = 'note';
    card.dataset.color = note.color;
    const text = document.createElement('textarea');
    text.setAttribute('aria-label','Note ' + (i+1));
    text.maxLength = 5000;
    text.value = note.text;
    text.oninput = () => { note.text = text.value; save(); };
    const color = document.createElement('select');
    color.setAttribute('aria-label','Note colour');
    colors.forEach(c => color.add(new Option(c,c)));
    color.value = note.color;
    color.onchange = () => { card.dataset.color = note.color = color.value; save(); };
    const remove = document.createElement('button');
    remove.textContent = 'Delete Note';
    remove.onclick = () => {
      if (confirm('Delete this sticky note?')) {
        state.notes.splice(i,1);
        save();
        renderNotes();
        $('add').focus();
      }
    };
    card.append(text,color,remove);
    $('stickies').append(card);
  });
}
$('notes').onclick = () => { renderNotes(); $('drawer').showModal(); };
$('add').onclick = () => {
  state.notes.push({color:'yellow',text:''});
  save();
  renderNotes();
  $('stickies').lastElementChild.querySelector('textarea').focus();
};
$('export').onclick = () => {
  const url = URL.createObjectURL(new Blob([JSON.stringify(state,null,2)], {type:'application/json'}));
  const link = document.createElement('a');
  link.href = url;
  link.download = course + '-backup.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
};
$('import').onclick = () => $('file').click();
$('file').onchange = async () => {
  try {
    const [file] = $('file').files;
    if (!file) return;
    if (file.size > 2_000_000) throw Error('Backup exceeds 2 MB.');
    const incoming = validate(JSON.parse(await file.text()));
    if (confirm('Replace this checklist’s progress and sticky notes with the backup?')) {
      state = incoming;
      save();
      render();
    }
  } catch (error) {
    alert(error instanceof SyntaxError ? 'The backup is not valid JSON.' : error.message);
  } finally {
    $('file').value = '';
  }
};
let audio, gain, timer;
$('volume').oninput = () => { if (gain) gain.gain.value = Number($('volume').value); };
function chord() {
  const time = audio.currentTime;
  [130.81,196,261.63,329.63].forEach((frequency,i) => {
    const tone = audio.createOscillator();
    const envelope = audio.createGain();
    tone.frequency.value = frequency;
    envelope.gain.setValueAtTime(0,time);
    envelope.gain.linearRampToValueAtTime(.18,time+1+i*.2);
    envelope.gain.linearRampToValueAtTime(0,time+5);
    tone.connect(envelope).connect(gain);
    tone.start(time);
    tone.stop(time+5);
  });
}
$('music').onclick = async () => {
  const button = $('music');
  button.disabled = true;
  try {
    if (audio) {
      clearInterval(timer);
      await audio.close();
      audio = gain = null;
    } else {
      audio = new AudioContext();
      await audio.resume();
      gain = audio.createGain();
      gain.gain.value = Number($('volume').value);
      gain.connect(audio.destination);
      chord();
      timer = setInterval(chord,5500);
    }
  } catch {
    if (audio) await audio.close().catch(() => {});
    audio = gain = null;
    alert('Focus music is unavailable in this browser.');
  } finally {
    button.textContent = audio ? 'Stop Focus Music' : 'Play Focus Music';
    button.setAttribute('aria-pressed',Boolean(audio));
    button.disabled = false;
  }
};
function quote() {
  const now = new Date();
  const day = Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()) / 86400000;
  $('quote').textContent = '“' + quotes[day % quotes.length] + '”';
}
let frame;
function updateReading() {
  if (frame) return;
  frame = requestAnimationFrame(() => {
    const root = document.scrollingElement;
    const distance = root.scrollHeight - root.clientHeight;
    const fraction = distance > 0 ? Math.max(0,Math.min(1,root.scrollTop/distance)) : 0;
    $('reading').style.width = (fraction*100) + '%';
    frame = 0;
  });
}
addEventListener('scroll',updateReading,{passive:true});
addEventListener('resize',updateReading);
new ResizeObserver(updateReading).observe(document.body);
quote();
setInterval(quote,30000);
render();
updateReading();
