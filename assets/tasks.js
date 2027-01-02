/* Speaking, writing, reading and the other listening tasks, the spelling trainer, and exam mode.
   Uses the functions in index.html. Task letters: see PARTS and the README. */
const PARTS = [
  { n: 1, t: 'Speaking & Writing', k: 'aritqwm', time: '50 to 65 minutes' },
  { n: 2, t: 'Reading', k: 'bcofg', time: '27 to 37 minutes' },
  { n: 3, t: 'Listening', k: 'sjlkehd', time: '22 to 37 minutes' }];
Object.assign(NAME, { a: 'Read Aloud', r: 'Repeat Sentence', i: 'Describe Image', t: 'Respond to a Situation', q: 'Answer Short Question', w: 'Summarize Written Text', m: 'Write Email',
  b: 'Reading & Writing: Fill in the Blanks', c: 'Multiple Choice, Multiple Answers', o: 'Reorder Paragraph', f: 'Fill in the Blanks', g: 'Multiple Choice, Single Answer',
  j: 'Multiple Choice, Multiple Answers', l: 'Fill in the Blanks', k: 'Multiple Choice, Single Answer', h: 'Highlight Incorrect Words', z: 'Spelling', y: 'Spelling' });
// questions in one test, from Pearson's 2026 score guide
const RANGE = { a: [6, 7], r: [10, 12], i: [3, 4], t: [2, 4], q: [5, 6], w: [1, 2], m: [2, 3], b: [5, 6], c: [1, 2], o: [2, 3], f: [4, 5], g: [1, 2], s: [1, 2], j: [1, 2], l: [2, 3], k: [1, 2], e: [1, 2], h: [1, 2], d: [3, 4] };
// the skills each task counts for
const SKILL = { a: 'RS', r: 'LS', i: 'S', t: 'S', q: 'LS', w: 'RW', m: 'W', b: 'RW', c: 'R', o: 'R', f: 'R', g: 'R', s: 'LW', j: 'L', l: 'LW', k: 'L', e: 'L', h: 'LR', d: 'LW' };
Object.assign(HOW, {
  a: 'You get 30 to 40 seconds to prepare. After the tone, read the text aloud. Content is scored by correct words; clear, smooth speech is worth even more.',
  r: 'You hear a sentence once. There is no tone: repeat it exactly as soon as the recording ends.',
  i: '25 seconds to look, a tone, then 40 seconds to speak. Say what it is, the main features, and a conclusion.',
  t: 'You hear and read a situation. 20 seconds to prepare, a tone, then 40 seconds to say what you would really say.',
  q: 'You hear a question once and answer with one or a few words. You have 10 seconds.',
  w: '10 minutes. Write a summary of 25 to 50 words in full sentences.',
  m: '9 minutes. Write an email of 50 to 120 words and cover all three points.',
  b: 'Choose the right word for each gap. One point for each.',
  c: 'More than one answer is right. Each right choice is a point, and each wrong choice takes one away, so do not guess.',
  o: 'Put the sentences in the right order. One point for each pair that is next to each other correctly.',
  f: 'Put words from the box into the gaps. Some words are left over.',
  g: 'Only one answer is right. A wrong answer costs nothing.',
  j: 'Read the question, then listen once. More than one answer is right. A wrong choice takes a point away.',
  l: 'Type the missing words while you listen. The spelling must be right.',
  k: 'Choose the paragraph that best summarizes the recording.',
  h: 'Some words in the text are different from what the speaker says. Select them while you listen. A wrong click takes a point away.' });
const DAY = 864e5, SPEECH = 'aritq', isSpeech = id => SPEECH.includes(id[0]), same = (x, w) => { const a = tokens(x), b = tokens(w); return a.length == b.length && a.every((t, i) => t.k == b[i].k); };
const unpack = (r, d) => { try { return JSON.parse(r.x) ?? d; } catch (e) { return d; } };
const pct = (s, m) => m ? Math.round(100 * s / m) + '%' : '–', shown = r => r.skip ? 'No time' : !r.m ? 'Check' : r.m == 1 ? (r.s ? 'Right' : 'Wrong') : r.s + '/' + r.m;
function maxOf(id) { const t = id[0], s = byId[id.split('_')[0]]; return t == 'd' ? tokens(line(id)).length : t == 'a' ? tokens(s.lines.join(' ')).length : t == 'o' ? s.lines.length - 1 : t == 'h' ? Object.keys(s.bad).length : 'bfl'.includes(t) ? s.ans.length : 'cj'.includes(t) ? s.a.length : { r: 3, i: 5, t: 3, q: 1, w: 4, m: 9, s: 6 }[t] || 1; }

/* ---------- home and lists ---------- */
function home() {
  quiet(); run = null; micRelease(); setupWords(); const due = dueWords().length, n = today(), ds = sents(), w = problems().length;
  const card = t => { const a = t == 'd' ? ds : of(t).map(s => s.id), d = a.filter(last).length; return `<button class="card" data-g="${t}"><span><b>${NAME[t]}</b><small>${d} of ${a.length} done</small></span></button>`; };
  show(`<main class="menu" id="home"><h1>Core Practice</h1><p class="mut" style="margin:0 0 18px">Version ${VER}${N ? '. Works offline.' : ''}</p>
  <div class="grid"><button class="big next" id="exam">Exam mode<small>The full test or one part, with the exam's questions, order and timing</small></button>
  <button class="big" id="spell">Spelling<small>${due ? plural(due, 'word') + ' you got wrong or should see again' : '20 words, about 5 minutes'}</small></button>
  <button class="big" id="common">Commonly misspelled words<small>${COMMONS().length} words, with the usual mistake in each</small></button>
  <button class="big" id="daily">Daily dictation<small>20 sentences, missed ones first.${n ? ` ${n} done today.` : ''}</small></button>
  <button class="big" id="miss">My mistakes<small>${w ? plural(w, 'question') + ' to try again, in all tasks. See them or save them as text' : 'Questions you get wrong, in all tasks, come here'}</small></button></div>
  ${PARTS.map(p => `<h2>${p.t}</h2><div class="grid">${[...p.k].map(card).join('')}</div>`).join('')}
  <h2>You</h2><div class="grid">
  <button class="card" id="pg"><span><b>Progress</b><small id="ss">${syncText()}</small></span></button>
  ${update ? `<button class="card" id="get"><span><b>New tests are ready</b><small id="up">Tap to download ${(update.reduce((a, p) => a + p.size, 0) / 1e6).toFixed(1)} MB</small></span></button>` : ''}</div><p class="warn">${esc(upMsg)}</p></main>`);
  $('exam').onclick = examMenu; $('spell').onclick = spellMenu; $('common').onclick = commonMenu; $('daily').onclick = daily; $('miss').onclick = problemMenu; $('pg').onclick = progress; on('[data-g]', b => list(b.dataset.g));
  if ($('get')) $('get').onclick = () => { const u = update; $('get').disabled = true; $('up').textContent = 'Downloading'; u.forEach(p => N.install(p.f, p.sha)); };
}
function list(t) {
  if ('sed'.includes(t)) return listOld(t);
  quiet(); run = null; micRelease(); const S = of(t), bk = () => list(t), many = 'rqbf'.includes(t) ? { r: 10, q: 10, b: 3, f: 4 }[t] : 0;
  show(menuTop(NAME[t]) + `<main class="menu"><p>${HOW[t]}</p>${many ? `<button class="next" id="mix" style="width:100%;margin-bottom:12px">Practise ${many}, newest to you first</button>` : ''}<div class="grid">${S.map((s, i) => { const l = last(s.id); return `<button class="card" data-i="${s.id}"><span><b>${'rq'.includes(t) ? esc(s.title) : i + 1 + '. ' + esc(s.title)}</b><small>${[s.kind, s.dur && !'rqat'.includes(t) ? Math.round(s.dur) + ' seconds' : '', l ? 'tried ' + plural(hist(s.id).length, 'time') : ''].filter(Boolean).map(esc).join(', ') || 'Not tried yet'}</small></span>${l ? `<b class="sc">${shown(l)}</b>` : ''}</button>`; }).join('')}</div></main>`, home);
  $('hm').onclick = home; if ($('mix')) $('mix').onclick = () => begin(few(S.map(s => s.id), many), { back: bk, label: NAME[t] });
  on('[data-i]', b => begin([b.dataset.i], { back: bk, label: byId[b.dataset.i].title }));
}
function results(r) {
  quiet(); micRelease(); if (r.spell) return spellResults(r);
  const ts = [...new Set(r.res.map(x => x.id[0]))], d = r.res.filter(x => x.id[0] == 'd');
  show(menuTop(r.label) + `<main>${scoreTable(r.res, ts)}<p class="mut">These are practice percentages, not exam scores.</p>${d.length ? kinds(d.map(x => x.id)) + (missed().length ? saveBtn : '') : ''}<h2>Your answers</h2>${answerList(r.res)}</main>`, r.back);
  $('hm').onclick = home; wireAnswers(r.res, () => results(r)); if ($('xs')) $('xs').onclick = saveMistakes;
}
const sum = L => L.reduce((a, x) => [a[0] + x.r.s, a[1] + x.r.m], [0, 0]);
const scoreTable = (res, ts) => `<table class="pt">${ts.map(t => { const L = res.filter(x => x.id[0] == t), [s, m] = sum(L), open = L.filter(x => !x.r.m && !x.r.skip).length; return `<tr><td>${NAME[t]}<br><span class="mut">${plural(L.length, 'question')}${open ? `, ${open} to check yourself` : ''}</span></td><td><b>${pct(s, m)}</b></td></tr>`; }).join('')}</table>`;
const answerList = res => res.map((x, i) => `<button class="card" data-r="${i}"><span>${esc(nameOf(x.id))}<small>${NAME[x.id[0]]}</small></span><b class="sc">${shown(x.r)}</b></button>`).join('');
const wireAnswers = (res, again) => on('[data-r]', b => { const x = res[+b.dataset.r]; review(x.id, x.r, { next: again, label: 'Back' }); });

/* ---------- mistakes in all tasks ---------- */
const TYPES = PARTS.flatMap(p => [...p.k]), idsOf = t => t == 'd' ? sents() : of(t).map(s => s.id);
/** Questions whose last try did not get all points, newest first. */
const problems = t => (t ? [t] : TYPES).flatMap(k => idsOf(k).filter(id => last(id) && last(id).s < last(id).m)).sort((a, b) => last(b).t - last(a).t);
function problemMenu() {
  quiet(); run = null; micRelease(); const P = problems(), W = mine().filter(k => streak(k) < 3).length, worst = [...P].sort((a, b) => last(a).s / last(a).m - last(b).s / last(b).m).slice(0, 15);
  show(menuTop('My mistakes') + `<main class="menu"><p>Every question where your last try did not get all the points. It leaves the list when you get it right.</p>
  ${P.length ? `<button class="big next" id="go">Try ${worst.length == 1 ? 'it' : worst.length} again<small>${P.length > 15 ? 'The 15 with the lowest scores' : 'All of them'}, mixed tasks</small></button>` : '<p><b>Nothing here yet.</b> Do some practice or an exam first.</p>'}
  ${P.length || W ? saveBtn : ''}${W ? `<button class="card" id="sw"><span><b>Spelling words</b><small>${plural(W, 'word')} you misspelled</small></span></button>` : ''}
  ${PARTS.map(p => { const T = [...p.k].filter(t => problems(t).length); return T.length ? `<h2>${p.t}</h2>${T.map(t => { const L = problems(t); return `<details class="pm"><summary>${NAME[t]} (${L.length})</summary><div class="row"><button class="next" data-t="${t}">Try ${L.length > 10 ? '10 of these' : L.length == 1 ? 'it' : 'these'} again</button>${t == 'd' ? '<button id="dm">See all corrections</button>' : ''}</div>${L.map(id => `<button class="card" data-v="${id}"><span>${esc(nameOf(id))}<small>See your answer and the right one</small></span><b class="sc">${shown(last(id))}</b></button>`).join('')}</details>`; }).join('')}` : ''; }).join('')}</main>`, home);
  $('hm').onclick = home; const go = ids => begin(ids, { back: problemMenu, label: 'My mistakes' });
  if ($('go')) $('go').onclick = () => go(worst); if ($('xs')) $('xs').onclick = saveMistakes; if ($('sw')) $('sw').onclick = spellMenu; if ($('dm')) $('dm').onclick = mistakes;
  on('[data-t]', b => go(problems(b.dataset.t).slice(-10))); on('[data-v]', b => review(b.dataset.v, last(b.dataset.v), { next: problemMenu, label: 'Back' }));
}
/** One question for the text file: the task, the user's answer and the right one. */
function problemText(id) {
  const t = id[0], s = byId[id], r = last(id), x = r.x || '', full = s.lines ? s.lines.join(' ') : '', none = '(nothing)', L = [];
  if ('bfl'.includes(t)) { const A = unpack(r, []); L.push(s.seg.map((g, i) => g + (i < s.ans.length ? `[${s.ans[i]}]` : '')).join('')); s.ans.forEach((w, i) => { if (!A[i] || !same(A[i], w)) L.push(`You wrote: ${A[i] || none}   Right: ${w}${s.why ? '   Why: ' + s.why[i] : ''}`); }); }
  else if ('cgjke'.includes(t)) { const P = t == 'e' ? r.a == null ? [] : [r.a] : unpack(r, []), R = [].concat(s.a); L.push('Text: ' + full); if (s.q) L.push('Question: ' + s.q); L.push('You chose: ' + (P.map(i => s.o[i]).join(' | ') || none), 'Right: ' + R.map(i => s.o[i]).join(' | ')); if (typeof s.why == 'string') L.push('Why: ' + s.why); }
  else if (t == 'o') { L.push('Right order:', ...s.lines.map((l, i) => `  ${i + 1}) ${l}`), 'Your order: ' + (unpack(r, []).map(i => i + 1).join(', ') || none), 'Why: ' + s.why); }
  else if (t == 'h') { const P = unpack(r, []).map(String), word = i => s.shown[i].replace(/[.,:;]$/, ''); L.push('Text: ' + full); for (const i in s.bad) if (!P.includes(i)) L.push(`You missed: "${word(i)}" was printed, the speaker said "${s.bad[i]}"`); P.filter(i => !s.bad[i]).forEach(i => L.push(`You selected "${word(i)}", but it was right`)); }
  else if ('ar'.includes(t)) L.push('Text: ' + full, 'The computer understood: ' + (x || '(you scored it yourself)'));
  else if (t == 'q') L.push('Question: ' + full, 'Right: ' + s.ans.join(' / '), 'You said: ' + (x || '(you scored it yourself)'));
  else if ('it'.includes(t)) { if (full) L.push('Situation: ' + full); const k = r.k ? [...r.k].map(Number) : autoTicks(s, x); L.push('You said: ' + (x || '(you scored it yourself)'), 'Not mentioned: ' + (s.points.filter((p, i) => !k[i]).map(p => p.t).join('; ') || 'nothing'), 'Sample: ' + s.model); }
  else { const j = judge(s, x); L.push('Your answer: ' + (x || none), 'Not found: ' + (j.pts.filter(p => !p.ok).map(p => p.t).join('; ') || 'nothing')); if (j.bad.length) L.push('Check the spelling: ' + j.bad.map(([w, b]) => w + (b ? ' > ' + b : '')).join(', ')); L.push(...j.tips, 'Sample: ' + s.model); }
  return `${s.title}   ${r.s}/${r.m}, ${new Date(r.t).toLocaleDateString('en-CA')}\n   ${L.join('\n   ').replace(/\n{2,}/g, '\n')}`;
}
/** All mistakes: the other tasks first, then the dictations and the spelling words. */
function allText() {
  const P = TYPES.filter(t => t != 'd').map(t => [t, problems(t)]).filter(x => x[1].length);
  return `CORE PRACTICE: MY MISTAKES\n${new Date().toLocaleDateString('en-CA')}\nFrom your last try of each question.\n\n${P.map(([t, L]) => `\n=== ${PARTS.find(p => p.k.includes(t)).t.toUpperCase()}: ${NAME[t].toUpperCase()} (${L.length}) ===\n\n${L.map((id, i) => `${i + 1}. ${problemText(id)}`).join('\n\n')}\n`).join('')}\n\n${mistakeText()}`;
}

/* ---------- writing helpers ---------- */
const TOOLS = '<div class="tool"><button type="button" data-c="cut">Cut</button><button type="button" data-c="copy">Copy</button><button type="button" data-c="paste">Paste</button></div>';
let clip = '';
/** The Cut, Copy and Paste buttons of the exam. They work on the text selected in the box. */
function tools(id) { app.querySelectorAll('[data-c]').forEach(b => { b.onmousedown = e => e.preventDefault(); b.onclick = () => { const e = $(id), a = e.selectionStart, z = e.selectionEnd, c = b.dataset.c; if (c != 'paste') clip = e.value.slice(a, z) || clip; if (c == 'cut') e.setRangeText('', a, z, 'end'); if (c == 'paste') e.setRangeText(clip, a, z, 'end'); e.focus(); e.dispatchEvent(new Event('input')); }; }); }
function copyText(t, where) { const e = document.createElement('textarea'); e.value = t; document.body.append(e); e.select(); document.execCommand('copy'); e.remove(); $(where).textContent = 'Copied. Paste it into Claude or ChatGPT.'; }

/* ---------- microphone ---------- */
const Mic = { stream: null, ctx: null, an: null, noise: .004, job: null }, RECS = new Map(), phone = /Android|iPhone|iPad/i.test(navigator.userAgent), SR = window.SpeechRecognition || window.webkitSpeechRecognition;
const canHear = () => !!SR && !phone && !N && db.sr !== 0;
async function micOn() {
  if (Mic.stream && Mic.stream.active) return true;
  try {
    Mic.stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: true, autoGainControl: true } });
    Mic.ctx = Mic.ctx || new AudioContext(); if (Mic.ctx.state == 'suspended') Mic.ctx.resume(); Mic.an = Mic.ctx.createAnalyser(); Mic.an.fftSize = 1024; Mic.ctx.createMediaStreamSource(Mic.stream).connect(Mic.an); return true;
  } catch (e) { Mic.stream = null; return false; }
}
function micStop() { const j = Mic.job; Mic.job = null; if (j) j.cancel(); }
function micRelease() { micStop(); if (Mic.stream) { Mic.stream.getTracks().forEach(t => t.stop()); Mic.stream = null; } }
const level = () => { if (!Mic.an) return 0; const b = new Float32Array(1024); Mic.an.getFloatTimeDomainData(b); return Math.sqrt(b.reduce((a, x) => a + x * x, 0) / 1024); };
function tone() { try { const c = Mic.ctx = Mic.ctx || new AudioContext(), o = c.createOscillator(), g = c.createGain(); o.frequency.value = 750; g.gain.value = .12; o.connect(g).connect(c.destination); o.start(); o.stop(c.currentTime + .4); } catch (e) { } }
/** Records until the time is over, 3 seconds of silence, or stop(). Calls done({url, d: seconds of speech, p: long pauses, x: text, quiet}). */
function record(max, tickFn, done) {
  const rec = new MediaRecorder(Mic.stream), parts = [], t0 = performance.now(), limit = Math.max(.008, Mic.noise * 2.5); let first = 0, lastV = 0, pauses = 0, over = false, sr = null, heard = '', srDone = true, recDone = false, closed = false;
  rec.ondataavailable = e => parts.push(e.data);
  const out = () => { if (closed || !recDone || !srDone) return; closed = true; clearTimeout(wait); if (Mic.job == job) Mic.job = null; done({ url: URL.createObjectURL(new Blob(parts, { type: rec.mimeType })), d: first ? Math.round((lastV - first) / 100) / 10 : 0, p: pauses, x: heard.trim(), quiet: !first }); }; let wait = 0;
  rec.onstop = () => { recDone = true; out(); };
  if (canHear()) try { sr = new SR(); sr.lang = 'en-CA'; sr.continuous = true; sr.interimResults = true; srDone = false; sr.onresult = e => { heard = [...e.results].map(r => r[0].transcript).join(' '); }; sr.onend = () => { srDone = true; if (over) out(); }; sr.onerror = () => { }; sr.start(); } catch (e) { srDone = true; }
  const stop = () => { if (over) return; over = true; clearInterval(iv); if (rec.state != 'inactive') rec.stop(); if (sr && !srDone) { try { sr.stop(); } catch (e) { } wait = setTimeout(() => { srDone = true; out(); }, 1800); } };
  const iv = setInterval(() => { const now = performance.now() - t0, l = level(); if (l > limit) { if (first && now - lastV > 1000) pauses++; first = first || now; lastV = now; } tickFn(now / 1000, l); if (now / 1000 >= max || now - lastV > 3000) stop(); }, 50);
  const job = { stop, cancel() { over = closed = true; clearInterval(iv); clearTimeout(wait); try { if (rec.state != 'inactive') rec.stop(); if (sr) sr.abort(); } catch (e) { } } };
  rec.start(); Mic.job = job; return job;
}

/* ---------- speaking ---------- */
const prepA = s => Math.max(30, Math.min(40, Math.round(words(s.lines.join(' ')).length * .7))), LIMIT = { r: 40, i: 40, t: 40, q: 10 };
/** One speaking question: prompt, preparation, tone, recording. send(r) gets the recording, or null without a microphone. */
async function speak(o, send) {
  const my = run, k = run.k, ok = await micOn(); if (run !== my || run.k != k || !$('rb')) return;
  let phase = 'wait', result = null, going = false; const box = $('rb'), nx = $('ck'), fin = () => { if (!going) { going = true; send(result); } };
  const rec = () => {
    phase = 'rec'; if ($('now')) $('now').remove(); box.innerHTML = `<b id="rs">Recording</b><div class="track"><i id="rbar"></i></div><div class="lvl"><i id="lv"></i></div>${ok ? '' : '<p class="mut" style="margin:10px 0 0">No microphone. Speak anyway and check yourself afterwards.</p>'}`;
    const t = (s, l) => { if ($('rbar')) { $('rbar').style.width = Math.min(100, 100 * s / o.max) + '%'; $('lv').style.width = Math.min(100, l * 500) + '%'; } };
    const end = r => { result = r; phase = 'done'; if (going === 'asked') { going = false; return fin(); } box.innerHTML = '<b>Completed</b>'; $('er').textContent = ''; };
    if (ok) record(o.max, t, end); else { const t0 = performance.now(); tick = setInterval(() => { const s = (performance.now() - t0) / 1000; t(s, 0); if (s >= o.max) { clearInterval(tick); end(null); } }, 100); }
  };
  const prep = n => {
    phase = 'prep'; const levels = []; box.innerHTML = `<b>Recording starts in <span id="cd2">${n}</span></b>`; if (!run.exam) { const b = document.createElement('button'); b.id = 'now'; b.textContent = 'Start now'; b.style.cssText = 'display:block;margin:12px auto 0'; box.append(b); b.onclick = () => go(); }
    let went = false; const go = () => { if (went) return; went = true; clearInterval(tick); clearInterval(noise); if (levels.length > 9) Mic.noise = Math.min(.02, levels.sort((a, b) => a - b)[levels.length >> 1]); box.innerHTML = '<b>…</b>'; tone(); setTimeout(() => { if (run === my && run.k == k && $('rb')) rec(); }, 450); };
    const noise = setInterval(() => { if (!$('cd2')) return clearInterval(noise); levels.push(level()); }, 100);
    tick = setInterval(() => { if (held) return; n--; if (n <= 0) go(); else $('cd2').textContent = n; }, 1000);
  };
  nx.onclick = () => { if (phase == 'done') return fin(); if (phase == 'rec') { nx.disabled = true; if (Mic.job) { going = 'asked'; Mic.job.stop(); } else { clearInterval(tick); fin(); } return; } $('er').textContent = phase == 'prep' ? 'The recording has not started yet.' : 'Listen first.'; };
  if (o.audio) { box.innerHTML = '<b>Listen</b>'; once(o.audio, 3, () => { clearInterval(tick); o.prep ? prep(o.prep) : rec(); }); } else prep(o.prep);
}
const recBox = '<div class="rec" id="rb" aria-live="polite"><b>…</b></div>', foot = () => `<button class="next" id="ck" style="width:100%;margin-top:8px">${run.exam ? 'Next' : 'Check'}</button><p class="warn" id="er"></p>`;
const autoTicks = (s, x) => s.points.map(p => x && covers(x, p.k) ? 1 : 0);
function speechScore(id, rec) {
  const t = id[0], s = byId[id], m = maxOf(id), x = rec ? rec.x : ''; if (rec && rec.quiet) return { s: 0, m }; if (!x) return { s: 0, m: 0 };
  if (t == 'a') return { s: compare(s.lines.join(' '), x).s, m };
  if (t == 'r') { const c = compare(s.lines[0], x), q = c.s / c.m; return { s: q == 1 ? 3 : q >= .5 ? 2 : q >= .2 ? 1 : 0, m }; }
  if (t == 'q') return { s: covers(x, s.ans) ? 1 : 0, m };
  const k = autoTicks(s, x); return { s: Math.round(m * k.reduce((a, b) => a + b, 0) / k.length), m, k: k.join('') };
}
function doSpeech() {
  quiet(); const id = cur(), t = id[0], s = byId[id], full = s.lines ? s.lines.join(' ') : '';
  screen(head() + `<main class="wide">${t == 'a' ? `<p class="mut">Read this text aloud after the tone.</p>${recBox}<div class="pass"><p>${esc(full)}</p></div>` : t == 'i' ? `<p class="mut">Describe the picture in detail after the tone.</p><div class="two"><div class="pic">${s.svg}</div><div>${recBox}</div></div>` : t == 't' ? `<p class="mut">Listen to the situation and read it. Then say what you would say.</p>${box}<div class="pass"><p>${esc(full)}</p></div>${recBox}` : `<p class="mut">${t == 'r' ? 'Listen, then repeat the sentence exactly. There is no tone.' : 'Listen, then answer with one or a few words. There is no tone.'}</p>${box}${recBox}`}${foot()}</main>`);
  const send = rec => { const r = { ...speechScore(id, rec), x: rec ? rec.x.slice(0, 1000) : '' }; if (rec) { r.d = rec.d; r.p = rec.p; RECS.set(id, rec.url); } answer(r); };
  run.grab = () => { micStop(); answer({ s: 0, m: maxOf(id), x: '' }); };
  speak(t == 'a' ? { prep: prepA(s), max: Math.min(40, Math.round(words(full).length * .6) + 8) } : t == 'i' ? { prep: 25, max: LIMIT.i } : t == 't' ? { audio: id + '_0', prep: 20, max: LIMIT.t } : { audio: id + '_0', max: LIMIT[t] }, send);
}
function rate(r, s, m) { r.s = s; r.m = m; save(); }
function revSpeech(id, r, o) {
  const t = id[0], s = byId[id], full = s.lines ? s.lines.join(' ') : '', x = r.x || '', m = maxOf(id), url = RECS.get(id), again = () => revSpeech(id, r, o);
  const say = t == 'a' ? words(full).length : words(x).length, wpm = r.d > 2 && say && t != 'q' ? Math.round(60 * say / r.d) : 0;
  const choices = t == 'q' ? [['Right', 1], ['Wrong', 0]] : t == 'r' ? [['Every word, in order', 3], ['At least half', 2], ['Less than half', 1], ['Almost nothing', 0]] : t == 'a' ? [['No mistakes', m], ['1 to 3 mistakes', m - 2], ['4 to 8 mistakes', m - 6], ['More', Math.round(m * .6)]] : [];
  const ks = r.k ? [...r.k].map(Number) : s.points ? autoTicks(s, x) : [];
  show(menuTop(t == 'r' || t == 'q' ? NAME[t] : s.title, o.label) + `<main class="wide"><p class="score"${r.m ? '' : ' style="font-size:32px"'}>${r.m ? shown(r) : 'Listen and check yourself'}</p>
  <div class="row">${url ? '<button id="me">Hear yourself</button>' : ''}${t != 'i' ? `<button id="it">${t == 'a' ? 'Hear a sample' : 'Hear the recording'}</button>` : ''}</div>
  ${t == 'i' ? `<div class="pic" style="max-width:520px">${s.svg}</div>` : t == 'q' ? `<p class="sent">${esc(full)}<br><b>${s.ans.map(esc).join(' / ')}</b></p>` : t == 't' ? `<div class="fa">${esc(full)}</div>` : ''}
  ${x ? `<h2>What the computer understood</h2>${'ar'.includes(t) ? diffHtml(compare(full, x)) + '<p class="mut">Yellow: not heard. Red: understood differently. A word the computer misunderstands is often one to say more clearly, but it also makes mistakes.</p>' : `<div class="a">${esc(x)}</div>`}` : 'ar'.includes(t) ? `<div class="pass"><p>${esc(full)}</p></div>` : ''}
  ${s.points ? `<h2>What did you say?</h2><p class="mut">Tick each point you mentioned.</p>${s.points.map((p, i) => `<button class="tick ${ks[i] ? 'on' : ''}" data-k="${i}">${esc(p.t)}</button>`).join('')}` : `<h2>${r.m ? 'Was this score fair?' : 'How did it go?'}</h2><p class="mut">Choose what you hear in your own recording.</p><div class="grid">${choices.map(([l, v]) => `<button data-v="${v}">${l}</button>`).join('')}</div>`}
  ${wpm || r.p ? `<h2>Flow</h2><div class="fa">${wpm ? `About ${wpm} words a minute. ${wpm < 100 ? 'That is slow. Say the words in groups, not one by one.' : wpm > 180 ? 'That is fast. Slow down a little so that every word is clear.' : 'That is a natural speed.'} ` : ''}${r.p ? `${plural(r.p, 'pause')} longer than one second.` : 'No long pauses.'}</div>` : ''}
  ${s.model ? `<h2>Sample answer</h2><div class="a r">${esc(s.model)}</div>` : ''}<p class="mut" style="margin-top:12px">Only the words are scored here. In the exam, pronunciation and fluency give up to 5 points each${t == 'q' ? ' in the other speaking tasks' : ''}, and this app cannot measure them.</p>
  <div class="stick"><button class="next" id="nx" style="width:100%">${o.label}</button></div></main>`, o.back || o.next);
  $('hm').onclick = $('nx').onclick = o.next; if ($('it')) $('it').onclick = () => from(id + '_0', 0, 0, 1);
  if ($('me')) $('me').onclick = () => { quiet(); au.src = url; au.play().catch(() => { }); };
  on('[data-v]', b => { rate(r, +b.dataset.v, m); again(); });
  on('[data-k]', b => { ks[+b.dataset.k] ^= 1; r.k = ks.join(''); const y = scrollY; rate(r, Math.round(m * ks.reduce((a, b) => a + b, 0) / ks.length), m); again(); scrollTo(0, y); });
}

/* ---------- writing: w and m ---------- */
function doWrite() {
  quiet(); const id = cur(), t = id[0], s = byId[id], R = RULE[t]; let left = t == 'w' ? 600 : 540, asked = false;
  screen(head() + `<div class="time"><span>Time to write</span><strong id="tl">${mmss(left)}</strong></div><main class="wide"><p class="mut">${t == 'w' ? 'Read the text and summarize it in 25 to 50 words.' : 'Read the situation and write an email of 50 to 120 words.'}</p><div class="pass">${s.lines.map(l => `<p>${esc(l)}</p>`).join('')}${t == 'm' ? `<ul>${s.points.map(p => `<li>${esc(p.t)}</li>`).join('')}</ul>` : ''}</div>
  <label for="su">${t == 'w' ? 'Your summary' : 'Your email'}</label><textarea id="su" rows="${t == 'w' ? 6 : 12}" ${PLAIN}></textarea>${TOOLS}<p class="wc" id="wc">0 words</p>${foot()}</main>`);
  const send = () => { const x = $('su').value.trim(), j = judge(s, x); answer({ s: j.s, m: j.m, x: x.slice(0, 1500) }); };
  run.grab = send; tools('su'); $('su').focus({ preventScroll: true });
  $('su').oninput = () => { const n = words($('su').value).length; $('wc').textContent = plural(n, 'word'); $('wc').className = 'wc ' + (n >= R.lo && n <= R.hi ? 'good' : n > R.hi ? 'bad' : ''); };
  tick = setInterval(() => { if (held) return; left--; $('tl').textContent = mmss(left); if (left <= 60) $('tl').className = 'low'; if (left <= 0) send(); }, 1000);
  $('ck').onclick = () => { const n = words($('su').value).length; if ((n < R.lo || n > R.hi) && !asked) { asked = true; $('er').textContent = `${plural(n, 'word')}. Aim for ${R.lo} to ${R.hi}, or tap again to go on.`; return; } send(); };
}
function revWrite(id, r, o) {
  const t = id[0], s = byId[id], x = r.x || '', j = judge(s, x), R = RULE[t], row = (n, p, of, d) => `<tr><td><b>${n}</b><br><span class="mut">${d}</span></td><td><b>${p}/${of}</b></td></tr>`, c = j.pts.filter(p => p.ok).length;
  show(menuTop(s.title, o.label) + `<main class="wide"><p class="score">${j.s}/${j.m}</p><p class="mut">${t == 'w' ? 'Content and length. Grammar and vocabulary (4 more points in the exam) are not checked here.' : 'Content, length, conventions and spelling. Organization, vocabulary and grammar (6 more points in the exam) are not checked here.'}</p>
  <table class="pt">${row('Content', j.content, t == 'w' ? 2 : 3, `${c} of ${j.pts.length} points found`)}${row('Length', j.form, 2, plural(j.n, 'word') + (j.form == 2 ? ', good' : j.form ? `. ${R.lo} to ${R.hi} is best` : '. This gives 0 for the whole answer'))}${t == 'm' ? row('Email conventions', j.conv, 2, `Greeting: ${j.hi ? 'yes' : 'no'}. Closing: ${j.bye ? 'yes' : 'no'}`) + row('Spelling', j.spell, 2, j.bad.length ? plural(j.bad.length, 'word') + ' to check' : 'No mistakes found') : ''}</table>
  <h2>Your answer</h2><div class="a" style="white-space:pre-wrap">${esc(x) || 'Nothing written'}</div>${j.bad.map(([w, b]) => `<div class="fa trap"><b>${esc(w)}</b>${b ? ` → <b>${esc(b)}</b>?` : ' is not in the dictionary.'}</div>`).join('')}${j.tips.map(p => `<div class="fa trap">${esc(p)}</div>`).join('')}
  <h2>Points</h2>${j.pts.map(p => `<div class="a ${p.ok ? 'r' : 'w'}"><em>${p.ok ? 'Found' : 'Not found'}</em>${esc(p.t)}</div>`).join('')}<p class="mut">Found by keywords. If you said it in other words, count it yourself.</p>
  <h2>Sample answer</h2><div class="a r" style="white-space:pre-wrap">${esc(s.model)}<br><span class="mut">${words(s.model).length} words</span></div>
  <button id="ai" style="width:100%;margin-top:8px">Copy for grammar feedback from an AI</button><p class="mut" id="am"></p><details><summary>The task again</summary><div class="pass">${s.lines.map(l => `<p>${esc(l)}</p>`).join('')}</div></details>
  <div class="stick"><button class="next" id="nx" style="width:100%">${o.label}</button></div></main>`, o.back || o.next);
  $('hm').onclick = $('nx').onclick = o.next;
  $('ai').onclick = () => copyText(`I am practising PTE Core "${NAME[t]}" (${R.lo} to ${R.hi} words). Score my answer for grammar and vocabulary${t == 'm' ? ' and organization' : ''} (0 to 2 each), explain each mistake in one line, and give a corrected version that stays close to mine.\n\nTask:\n${s.lines.join(' ')}${t == 'm' ? '\n- ' + s.points.map(p => p.t).join('\n- ') : ''}\n\nMy answer:\n${x}`, 'am');
}

/* ---------- gaps, choices, order, wrong words ---------- */
function ready(wait, send, empty, warn) { let asked = false; run.grab = send; $('ck').onclick = () => { if (empty() && !asked) { asked = true; $('er').textContent = warn; return; } send(); }; if (wait) once(cur() + '_0', wait, () => { }); }
const gapText = (s, f) => s.seg.map((x, i) => esc(x) + (i < s.ans.length ? f(i) : '')).join('');
const gapScore = (s, A) => s.ans.filter((w, i) => A[i] && same(A[i], w)).length;
function doGaps() {
  quiet(); const id = cur(), t = id[0], s = byId[id], A = s.ans.map(() => ''), send = () => { const g = t == 'f' ? A : [...app.querySelectorAll('[data-n]')].map(e => e.value.trim().slice(0, 40)); answer({ s: gapScore(s, g), m: s.ans.length, x: JSON.stringify(g) }); };
  const gap = i => t == 'b' ? `<select data-n="${i}" aria-label="Gap ${i + 1}"><option value=""></option>${s.o[i].map(w => `<option>${esc(w)}</option>`).join('')}</select>` : t == 'l' ? `<input type="text" data-n="${i}" aria-label="Gap ${i + 1}" ${PLAIN}>` : `<button class="gp" data-n="${i}" aria-label="Gap ${i + 1}"></button>`;
  screen(head() + `<main class="wide"><p class="mut">${t == 'b' ? 'Choose the best word for each gap.' : t == 'l' ? 'Type the missing words as you hear them.' : 'Put a word into each gap. Drag it, or tap it. Tap a gap to empty it.'}</p>${t == 'l' ? box : ''}<div class="pass gap"><p>${gapText(s, gap)}</p></div>${t == 'f' ? '<div class="bank" id="bk"></div>' : ''}${foot()}</main>`);
  if (t == 'f') {
    let at = -1, drag = null; const put = (w, i) => { const o = A.indexOf(w); if (o >= 0) A[o] = ''; A[i] = w; at = -1; draw(); };
    const draw = () => {
      app.querySelectorAll('.gp').forEach((e, i) => { e.textContent = A[i] || ''; e.classList.toggle('on', i == at); e.draggable = !!A[i]; e.onclick = () => { if (A[i]) { A[i] = ''; at = i; } else at = at == i ? -1 : i; draw(); }; e.ondragstart = () => { drag = A[i]; }; e.ondragover = v => v.preventDefault(); e.ondrop = v => { v.preventDefault(); if (drag) put(drag, i); }; });
      $('bk').innerHTML = s.box.filter(w => !A.includes(w)).map(w => `<button draggable="true" data-w="${esc(w)}">${esc(w)}</button>`).join('');
      on('[data-w]', b => { const i = at >= 0 ? at : A.indexOf(''); if (i >= 0) put(b.dataset.w, i); }); app.querySelectorAll('[data-w]').forEach(b => b.ondragstart = e => { drag = b.dataset.w; e.dataTransfer.setData('text', drag); });
      $('bk').ondragover = v => v.preventDefault(); $('bk').ondrop = v => { v.preventDefault(); const o = A.indexOf(drag); if (o >= 0) { A[o] = ''; draw(); } };
    }; draw();
  }
  const fields = [...app.querySelectorAll('.pass input')]; fields.forEach((e, i) => e.onkeydown = v => { if (v.key == 'Enter') (fields[i + 1] || $('ck')).focus(); });
  ready(t == 'l' ? 7 : 0, send, () => t == 'f' ? A.includes('') : [...app.querySelectorAll('[data-n]')].some(e => !e.value.trim()), 'Some gaps are empty. A wrong word costs nothing. Tap again to go on.');
}
const fixed = (w, g) => g && same(g, w) ? `<b class="good">${esc(w)}</b>` : `<span class="fix">${g ? `<s>${esc(g)}</s> ` : ''}<b>${esc(w)}</b></span>`;
function wrap(s, o, html, audio) { show(menuTop(s.title, o.label) + `<main class="wide">${html}${audio ? text(s) + bar(o) : `<div class="stick"><button class="next" id="nx" style="width:100%">${o.label}</button></div>`}</main>`, o.back || o.next); $('hm').onclick = o.next; if (audio) wire(o, s.id + '_0'); else $('nx').onclick = o.next; }
function revGaps(id, r, o) {
  const t = id[0], s = byId[id], A = unpack(r, []); wrap(s, o, `<p class="score">${r.s}/${r.m}</p><div class="pass gap"><p>${gapText(s, i => fixed(s.ans[i], A[i]))}</p></div>${s.why ? `<h2>Why</h2>${s.why.map((w, i) => `<div class="fa ${A[i] == s.ans[i] ? '' : 'trap'}"><b>${esc(s.ans[i])}</b>: ${esc(w)}</div>`).join('')}` : ''}${t == 'l' && r.s < r.m ? '<p class="mut">Words you nearly got right are now in your spelling list.</p>' : ''}`, t == 'l');
}
function doChoice() {
  quiet(); const id = cur(), t = id[0], s = byId[id], multi = 'cj'.includes(t), hear = 'jk'.includes(t); let P = [];
  screen(head() + `<main class="wide"><p class="mut">${multi ? 'More than one answer is right.' : 'Only one answer is right.'}</p>${hear ? box : ''}<div class="${hear ? '' : 'two'}">${hear ? '' : `<div class="pass" style="font-size:17px">${s.lines.map(l => `<p>${esc(l)}</p>`).join('')}</div>`}<div><p><b>${esc(s.q)}</b></p>${s.o.map((x, i) => `<button class="opt ${multi ? 'sq' : ''}" data-o="${i}">${esc(x)}</button>`).join('')}</div></div>${foot()}</main>`);
  on('.opt', b => { const i = +b.dataset.o; P = multi ? P.includes(i) ? P.filter(x => x != i) : [...P, i] : P[0] == i ? [] : [i]; app.querySelectorAll('.opt').forEach((e, k) => e.classList.toggle('on', P.includes(k))); });
  ready(hear ? t == 'j' ? 7 : 5 : 0, () => { const hit = P.filter(i => s.a.includes(i)).length; answer({ s: Math.max(0, hit - (P.length - hit)), m: s.a.length, x: JSON.stringify(P) }); }, () => !P.length, multi ? 'Choose at least one. Tap again to skip.' : 'Choose one. A wrong answer costs nothing.');
}
function revChoice(id, r, o) {
  const s = byId[id], P = unpack(r, []), hear = 'jk'.includes(id[0]); wrap(s, o, `<p class="score">${shown(r)}</p><p><b>${esc(s.q)}</b></p>${s.o.map((x, i) => { const y = s.a.includes(i), p = P.includes(i); return `<div class="a ${y ? 'r' : p ? 'w' : ''}">${y ? `<em>${p ? 'Right' : 'You missed this'}</em>` : p ? '<em>Wrong</em>' : ''}${esc(x)}</div>`; }).join('')}<h2>Why</h2><div class="fa">${esc(s.why)}</div>${hear ? '' : `<h2>Text</h2><div class="pass" style="font-size:17px">${s.lines.map(l => `<p>${esc(l)}</p>`).join('')}</div>`}`, hear);
}
const pairs = A => A.reduce((n, x, i) => n + (i && A[i - 1] + 1 == x ? 1 : 0), 0);
function doOrder() {
  quiet(); const s = byId[cur()]; let L = [...s.mix], G = [], sel = -1, drag = -1;
  screen(head() + `<main class="wide"><p class="mut">Move all the boxes to the right side in the right order. Tap a box to add it, or drag it.</p><div class="two"><div><b>Boxes</b><div class="col" id="ca"></div></div><div><b>Your order</b><div class="col" id="cb"></div><div class="row" style="margin-top:8px"><button id="mu">Up</button><button id="md">Down</button><button id="mb">Put back</button></div></div></div>${foot()}</main>`);
  const move = (x, to, at) => { L = L.filter(y => y != x); G = G.filter(y => y != x); if (to == 'b') G.splice(at, 0, x); else L.push(x); draw(); };
  const draw = () => {
    const h = (A, c) => A.map(x => `<button draggable="true" data-x="${x}" class="${c && x == sel ? 'on' : ''}">${esc(s.lines[x])}</button>`).join(''); $('ca').innerHTML = h(L, 0); $('cb').innerHTML = h(G, 1);
    app.querySelectorAll('#ca [data-x]').forEach(b => b.onclick = () => { sel = +b.dataset.x; move(sel, 'b', G.length); }); app.querySelectorAll('#cb [data-x]').forEach(b => b.onclick = () => { sel = sel == +b.dataset.x ? -1 : +b.dataset.x; draw(); });
    app.querySelectorAll('[data-x]').forEach(b => b.ondragstart = e => { drag = +b.dataset.x; e.dataTransfer.setData('text', '' + drag); });
  };
  for (const c of ['a', 'b']) { const e = $('c' + c); e.ondragover = v => v.preventDefault(); e.ondrop = v => { v.preventDefault(); if (drag < 0) return; const K = [...e.children].filter(b => +b.dataset.x != drag), i = K.findIndex(b => { const q = b.getBoundingClientRect(); return v.clientY < q.top + q.height / 2; }); sel = drag; move(drag, c, i < 0 ? K.length : i); drag = -1; }; }
  const step = d => { const i = G.indexOf(sel), k = i + d; if (i < 0 || k < 0 || k >= G.length) return;[G[i], G[k]] = [G[k], G[i]]; draw(); };
  $('mu').onclick = () => step(-1); $('md').onclick = () => step(1); $('mb').onclick = () => { if (G.includes(sel)) { const x = sel; sel = -1; move(x, 'a'); } }; draw();
  ready(0, () => answer({ s: pairs(G), m: s.lines.length - 1, x: JSON.stringify(G) }), () => L.length > 0, 'Some boxes are still on the left. Tap again to go on.');
}
function revOrder(id, r, o) { const s = byId[id], G = unpack(r, []); wrap(s, o, `<p class="score">${r.s}/${r.m}</p><p class="mut">One point for each pair in the right order.</p><div class="two"><div><h2 style="margin-top:0">Your order</h2>${G.map((x, i) => `<div class="a ${i && G[i - 1] + 1 == x ? 'r' : ''}">${i && G[i - 1] + 1 == x ? '<em>+1</em>' : ''}${esc(s.lines[x])}</div>`).join('') || '<p>Nothing</p>'}</div><div><h2 style="margin-top:0">Right order</h2>${s.lines.map(l => `<div class="a">${esc(l)}</div>`).join('')}</div></div><h2>The links</h2><div class="fa">${esc(s.why)}</div>`); }
function doWrong() {
  quiet(); const s = byId[cur()], P = new Set(); screen(head() + `<main class="wide"><p class="mut">Select the words that are different from what the speaker says.</p>${box}<p class="pass hw">${s.shown.map((w, i) => `<span data-i="${i}">${esc(w)}</span>`).join(' ')}</p>${foot()}</main>`);
  on('.hw span', e => { const i = e.dataset.i; P.has(i) ? P.delete(i) : P.add(i); e.classList.toggle('on', P.has(i)); });
  ready(7, () => { const hit = [...P].filter(i => s.bad[i]).length; answer({ s: Math.max(0, hit - (P.size - hit)), m: Object.keys(s.bad).length, x: JSON.stringify([...P]) }); }, () => !P.size, 'No words selected. Tap again to go on.');
}
function revWrong(id, r, o) { const s = byId[id], P = unpack(r, []).map(String); wrap(s, o, `<p class="score">${r.s}/${r.m}</p><p class="pass hw">${s.shown.map((w, i) => { const b = s.bad[i], p = P.includes('' + i); return b ? `<span class="fix" style="background:${p ? 'var(--okb)' : 'var(--trap)'}"><s>${esc(w)}</s> <b>${esc(b)}</b></span>` : p ? `<span style="background:var(--nob)">${esc(w)}</span>` : esc(w); }).join(' ')}</p><p class="mut">Green: you found it. Yellow: you missed it. Red: this word was right.</p>`, true); }

const doTask = () => { const t = cur()[0]; ('zy'.includes(t) ? doSpell : SPEECH.includes(t) ? doSpeech : 'wm'.includes(t) ? doWrite : 'bfl'.includes(t) ? doGaps : t == 'o' ? doOrder : t == 'h' ? doWrong : doChoice)(); };
const revTask = (id, r, o) => { const t = id[0]; (SPEECH.includes(t) ? revSpeech : 'wm'.includes(t) ? revWrite : 'bfl'.includes(t) ? revGaps : t == 'o' ? revOrder : t == 'h' ? revWrong : revChoice)(id, r, o); };

/* ---------- spelling ---------- */
const ZIDS = () => of('z').flatMap(s => s.words.map((_, i) => s.id + '_' + i)), wordOf = id => { if (id[0] == 'y') return id.slice(2); const [a, b] = id.split('_'); return byId[a].words[b]; };
let ZMAP = {}; const canon = w => tokens(w)[0]?.k || w.toLowerCase();
const streak = id => { let n = 0; for (const x of [...hist(id)].reverse()) { if (x.s < x.m) break; n++; } return n; }, GAP = [0, DAY * .8, DAY * 3, DAY * 7, DAY * 21];
const gone = id => id[0] == 'y' && last(id)?.w == 1, mine = () => Object.keys(db.hist).filter(k => (k[0] == 'y' || k[0] == 'z' && ZMAP[canon(wordOf(k))]) && hist(k).some(x => x.s < x.m) && !gone(k));
const isDue = id => last(id) && !gone(id) && Date.now() - last(id).t >= GAP[Math.min(4, streak(id))], dueWords = () => [...Object.keys(db.hist)].filter(k => 'zy'.includes(k[0]) && (k[0] == 'y' || byId[k.split('_')[0]]) && isDue(k)).sort((a, b) => streak(a) - streak(b) || last(a).t - last(b).t);
/** Words misspelled in another task go to the spelling list. */
function slips(id, r) {
  const t = id[0], x = r.x || ''; if (t == 'd') return compare(line(id), x).w.filter(w => w.t && w.g && w.t.k[0] != '#' && (w.k == 'spell' || w.k == 'wrong' && ZMAP[w.t.k] && ZMAP[w.t.k].split('_')[0] == (ZMAP[canon(w.g)] || '').split('_')[0])).map(w => [w.w, w.g, id]);
  if (t == 'l') return unpack(r, []).map((g, i) => [byId[id].ans[i], g]).filter(([w, g]) => g && !same(g, w) && near(canon(w), canon(g)));
  return 'swm'.includes(t) ? misspelt(x, byId[id]).filter(b => b[1]).map(([g, w]) => [w, g]) : [];
}
function harvest(id, r, t0) { slips(id, r).forEach(([w, g, q], i) => { w = w.toLowerCase().replace(/’/g, "'"); if (!/^[a-z][a-z'-]{2,29}$/.test(w)) return; const k = ZMAP[canon(w)] || 'y-' + w, e = { s: 0, m: 1, x: g.slice(0, 40) }; if (q) e.q = q; if (!t0) return add(k, e); const h = db.hist[k] = db.hist[k] || [], at = t0 + 1 + i; if (!h.some(y => y.t == at)) { h.push({ t: at, ...e }); h.sort((a, b) => a.t - b.t); } }); }
function setupWords() { ZMAP = {}; of('z').forEach(s => s.words.forEach((w, i) => ZMAP[canon(w)] = s.id + '_' + i)); if (!db.mig) { for (const id of Object.keys(db.hist)) if ('sd'.includes(id[0]) && byId[id.split('_')[0]]) hist(id).slice().forEach(r => harvest(id, r, r.t)); db.mig = 1; save(); } }
const spell20 = () => { const d = dueWords().slice(0, 20); return [...d, ...few(ZIDS().filter(x => !last(x)), 20 - d.length)]; };
function spellMenu() {
  quiet(); run = null; const M = mine().sort((a, b) => streak(a) - streak(b) || last(b).t - last(a).t), due = dueWords().length, st = k => { const n = streak(k); return n >= 3 ? 'Learned' : n ? n + ' of 3' : 'Wrong'; };
  show(menuTop('Spelling') + `<main class="menu"><button class="big next" id="go">Practise 20 words<small>${due ? plural(due, 'word') + ' to repeat, then new ones' : 'New words first. Mistakes come back later'}</small></button>
  <p>You hear the word, a sentence, and the word again. A word you get wrong comes back in the same round, then after 1, 3 and 7 days. Words you misspell in dictations, gaps, summaries and emails are added by themselves.</p>
  <button class="card" id="cm"><span><b>Commonly misspelled words</b><small>${COMMONS().length} words with the usual mistake in each. ${COMMONS().filter(k => streak(k) >= 3).length} learned</small></span></button>
  <h2>Groups</h2><div class="grid">${of('z').map(s => { const ids = s.words.map((_, i) => s.id + '_' + i); return `<button class="card" data-z="${s.id}"><span><b>${esc(s.title)}</b><small>${ids.filter(last).length} of ${ids.length} tried, ${ids.filter(k => streak(k) >= 3).length} learned</small></span></button>`; }).join('')}</div>
  <h2>Your words</h2><div class="row"><input type="text" id="nw" placeholder="Add a word" aria-label="Add a word" ${PLAIN} style="margin:0"><button id="ad" style="flex:none">Add</button></div><p class="warn" id="er"></p>
  ${M.length ? `<button id="gm" style="width:100%;margin-bottom:12px">Practise only these</button>${M.map(k => { const g = hist(k).filter(x => x.s < x.m && x.x).slice(-1)[0]; return `<div class="card" style="border-bottom:1px solid var(--line);margin:0;padding:10px 0"><span><b>${esc(wordOf(k))}</b><small>${g ? 'You wrote: ' + esc(g.x) : 'Added by you'}</small></span><small>${st(k)}</small>${k[0] == 'y' ? `<button data-d="${esc(k)}">Remove</button>` : ''}</div>`; }).join('')}` : '<p class="mut">Your misspelled words will appear here.</p>'}</main>`, home);
  $('cm').onclick = commonMenu; $('hm').onclick = home; const go = (ids, label) => begin(ids, { back: spellMenu, label, spell: true }); $('go').onclick = () => go(spell20(), 'Spelling'); if ($('gm')) $('gm').onclick = () => go(M.slice(0, 20), 'Your words');
  on('[data-z]', b => go(byId[b.dataset.z].words.map((_, i) => b.dataset.z + '_' + i).sort((a, c) => streak(a) - streak(c)), byId[b.dataset.z].title)); on('[data-d]', b => { add(b.dataset.d, { s: 1, m: 1, w: 1 }); spellMenu(); });
  const put = () => { const w = $('nw').value.trim().toLowerCase(); if (!/^[a-z][a-z'-]{1,29}$/.test(w)) { $('er').textContent = 'Type one English word.'; return; } const sure = DICT.has(w) || $('nw').dataset.w == w; if (!sure) { $('nw').dataset.w = w; $('er').textContent = `“${w}” is not in the dictionary. Check it, or tap Add again.`; return; } add(ZMAP[canon(w)] || 'y-' + w, { s: 0, m: 1 }); spellMenu(); };
  $('ad').onclick = put; $('nw').onkeydown = e => { if (e.key == 'Enter') put(); };
}
const slipOf = id => { const [a, b] = id.split('_'); return id[0] == 'z' ? byId[a].slip[b] : ''; }, COMMONS = () => ZIDS().filter(slipOf);
/** Words that are often misspelled, with the usual wrong spelling. */
function commonMenu() {
  quiet(); run = null; const C = COMMONS().sort((a, b) => wordOf(a).toLowerCase() < wordOf(b).toLowerCase() ? -1 : 1);
  show(menuTop('Commonly misspelled words') + `<main class="menu"><p>The letters that people leave out or change are marked. Pearson does not publish a list, so these are words that learners often misspell and that fit the everyday topics of PTE Core.</p><button class="big next" id="go">Practise 20 of them<small>Mistakes first, then words you have not tried</small></button>
  <div class="grid">${C.map(k => `<div class="card cmn"><span><b class="cw">${letters(wordOf(k), slipOf(k))}</b><small>not <span class="bad">${letters(slipOf(k), wordOf(k))}</span>${last(k) ? streak(k) >= 3 ? ', learned' : last(k).s ? ', right last time' : ', wrong last time' : ''}</small></span><button data-h="${k}" aria-label="Hear ${esc(wordOf(k))}">Hear it</button></div>`).join('')}</div></main>`, spellMenu);
  $('hm').onclick = home; on('[data-h]', b => from(b.dataset.h, 0, 0, 1)); $('go').onclick = common20;
}
function common20() { const C = COMMONS(), q = [...C.filter(isDue).sort((a, b) => streak(a) - streak(b)), ...few(C.filter(k => !last(k)), 20)].slice(0, 20); begin(q.length ? q : few(C, 20), { back: commonMenu, label: 'Commonly misspelled words', spell: true }); }
/** The right word with the letters that were missed or wrong marked. */
function letters(w, g) { const a = [...w.toLowerCase()], b = [...g.toLowerCase()], D = a.map(() => 0).concat(0).map(() => Array(b.length + 1).fill(0)); for (let i = a.length - 1; i >= 0; i--)for (let j = b.length - 1; j >= 0; j--)D[i][j] = a[i] == b[j] ? D[i + 1][j + 1] + 1 : Math.max(D[i + 1][j], D[i][j + 1]); let i = 0, j = 0, h = ''; while (i < a.length) { if (j < b.length && a[i] == b[j]) { h += esc(w[i]); i++; j++; } else if (j < b.length && D[i][j + 1] >= D[i + 1][j]) j++; else { h += `<mark>${esc(w[i])}</mark>`; i++; } } return h; }
function doSpell() {
  quiet(); const id = cur(), w = wordOf(id), z = id[0] == 'z', s = z ? byId[id.split('_')[0]] : null, src1 = hist(id).slice().reverse().find(x => x.q)?.q, heard = z ? id : src1 && byId[src1.split('_')[0]] ? src1 : '', sentence = z ? s.lines[id.split('_')[1]] : heard ? line(heard) : '', hole = sentence.replace(new RegExp(`\\b${w}\\b`, 'i'), '_____');
  screen(head() + `<main><div id="q"><p class="sent">${esc(hole) || 'Write your word.'}</p><div class="row"><button id="ha">${heard ? 'Hear it again' : 'Show it again'}</button>${heard ? '<button id="hs">Slowly</button>' : ''}</div><p class="lett" id="fl" aria-live="polite"></p></div><label for="sp">${z ? 'The word' : 'The missing word'}</label><input type="text" id="sp" class="sp" ${PLAIN}>${foot()}<div id="fb"></div></main>`);
  const play = v => { if (heard) return from(heard, 0, 0, v || 1); $('fl').textContent = w; if (!N && window.speechSynthesis) { const u = new SpeechSynthesisUtterance(w); u.lang = 'en-CA'; speechSynthesis.cancel(); speechSynthesis.speak(u); } clearTimeout(play.t); play.t = setTimeout(() => { if ($('fl')) $('fl').textContent = ''; }, 2000); };
  play(); $('ha').onclick = () => { play(); $('sp').focus(); }; if ($('hs')) $('hs').onclick = () => { play(.75); $('sp').focus(); }; $('sp').focus();
  let stage = 0; const check = () => {
    const x = $('sp').value.trim(); $('er').textContent = ''; if (!x) { $('er').textContent = 'Type the word.'; return; } const ok = same(x, w) || x.toLowerCase() == w.toLowerCase();
    if (stage == 1) { if (ok) advance(); else $('er').textContent = 'Not yet. Look at the word above and type every letter.'; return; } if (stage == 2) return advance();
    add(id, { s: ok ? 1 : 0, m: 1, ...(ok ? {} : { x: x.slice(0, 40) }) }); run.res.push({ id, r: last(id) });
    if (ok) { stage = 2; $('sp').readOnly = true; $('fb').innerHTML = `<div class="a r"><em>Correct</em>${esc(sentence || w)}</div>`; $('ck').textContent = 'Next'; return; }
    stage = 1; if (run.ids.slice(run.k + 1).filter(y => y == id).length < 1) run.ids.splice(Math.min(run.ids.length, run.k + 4), 0, id);
    $('fb').innerHTML = `<div class="a w"><em>You wrote</em><span class="bad">${letters(x, w)}</span></div><p class="lett">${letters(w, x)}</p>${z ? `<div class="fa">${esc(s.tip)}</div>` : ''}`; $('q').after($('fb')); document.querySelector('label[for=sp]').textContent = 'Now type it correctly'; $('sp').value = ''; $('ck').textContent = 'Next'; $('sp').focus();
  };
  $('ck').textContent = 'Check'; $('ck').onclick = check; $('sp').onkeydown = e => { if (e.key == 'Enter') { e.preventDefault(); check(); } };
}
function spellResults(r) { const firsts = [...new Map([...r.res].reverse().map(x => [x.id, x])).values()].reverse(), ok = firsts.filter(x => x.r.s).length; show(menuTop(r.label) + `<main><p class="score">${ok}/${firsts.length}</p><p>right the first time.</p>${firsts.filter(x => !x.r.s).map(x => `<div class="card" style="margin:0;padding:10px 0"><span class="lett" style="font-size:22px;margin:0">${letters(wordOf(x.id), x.r.x || '')}</span><s>${esc(x.r.x || '')}</s></div>`).join('')}<button class="next" id="mo" style="width:100%;margin-top:16px">20 more</button></main>`, r.back); $('hm').onclick = home; $('mo').onclick = r.back == commonMenu ? common20 : () => begin(spell20(), { back: spellMenu, label: 'Spelling', spell: true }); }

/* ---------- exam mode ---------- */
let sect = null;
function stopClock() { clearInterval(sect); sect = null; }
/** The clock of Reading and Listening. It stops during Summarize Spoken Text, which has its own 8 minutes. */
function startClock() {
  let t = Date.now(); sect = setInterval(() => {
    const now = Date.now(), dt = (now - t) / 1000; t = now; if (!run || !run.clock) return stopClock(); if (cur()[0] == 's') return; run.clock.left = Math.max(0, run.clock.left - dt); const e = $('ck0'); if (e) { e.textContent = mmss(run.clock.left); e.classList.toggle('low', run.clock.left < 120); }
    if (run.clock.left <= 0) { stopClock(); if ($('dlg')) $('dlg').remove(); const r = run; r.over = true; const rest = r.ids.slice(r.k + 1); const f = r.after; r.after = x => { rest.forEach(id => x.res.push({ id, r: { s: 0, m: maxOf(id), skip: true } })); f(x); }; (r.grab || advance)(); }
  }, 250);
}
const draw1 = t => { const [a, b] = RANGE[t], pool = t == 'd' ? sents() : of(t).map(s => s.id); return few(pool, a + Math.floor(Math.random() * (b - a + 1))); };
/** Pearson gives ranges for each part. The clock grows with the number of questions, from the shortest to the longest time. */
function clockFor(p, ids) { const n = ids.filter(x => x[0] != 's').length; return p.n == 2 ? 60 * (27 + 2 * (n - 13)) : p.n == 3 ? Math.round(60 * (12.5 + (n - 9) * 5.5 / 6)) : 0; }
const partMins = (p, ids) => p.n == 1 ? '50 to 65 minutes' : Math.round((clockFor(p, ids) + 560 * ids.filter(x => x[0] == 's').length) / 60) + ' minutes';
function examMenu() {
  quiet(); run = null; micRelease(); const H = PARTS.map(p => last('x' + p.n));
  show(menuTop('Exam mode') + `<main class="menu"><p>Same tasks, order, number of questions and timing as PTE Core. Recordings play once, you cannot go back or pause, and there is no feedback until the end.</p>
  <button class="big next" data-p="123">Full test<small>All three parts, about 2 hours</small></button><h2>One part</h2><div class="grid">${PARTS.map((p, i) => `<button class="big" data-p="${p.n}">Part ${p.n}: ${p.t}<small>${p.time}${H[i] ? `. Last: ${pct(H[i].s, H[i].m)}` : ''}</small></button>`).join('')}</div>
  <h2>What is in the test</h2><div class="grid">${PARTS.map(p => `<table class="pt"><tr><th>${p.t}</th><th>Questions</th></tr>${[...p.k].map(t => `<tr><td>${NAME[t]}</td><td>${RANGE[t].join('–')}</td></tr>`).join('')}</table>`).join('')}</div>
  <p class="mut">Use headphones and a quiet room, and keep paper ready for notes. Pearson does not publish the exact clock for each test, only ranges, so the clock here is set inside the official range for the number of questions you get.</p></main>`, home);
  $('hm').onclick = home; on('[data-p]', b => startExam(PARTS.filter(p => b.dataset.p.includes(p.n))));
}
function startExam(parts) { const E = { parts: parts.map(p => ({ p, ids: [...p.k].flatMap(draw1) })), done: [] }; const next = () => { const x = E.parts[E.done.length]; if (!x) return examDone(E); partIntro(x, E, next); }; next(); }
function partIntro(x, E, next) {
  quiet(); const { p, ids } = x;
  show(menuTop(`Part ${p.n}: ${p.t}`, 'Exit') + `<main><h1>Part ${p.n}: ${p.t}</h1><p>${plural(ids.length, 'question')}, ${p.n == 1 ? 'about ' : ''}${partMins(p, ids)}.</p><ul class="inst">${(p.n == 1 ? ['Each question has its own time. There is no clock for the whole part.', 'The recording stops after 3 seconds of silence, so start at once and keep talking.', 'You can record each answer only once.'] : p.n == 2 ? ['One clock for all questions. Look at it often: unanswered questions get no points.', 'Do not spend too long on one text.'] : ['Each recording starts by itself and plays once.', 'Summarize Spoken Text has its own 8 minutes. All other questions share one clock.']).concat('Press Next to go on. You cannot go back.').map(t => `<li>${t}</li>`).join('')}</ul>${p.n == 1 ? '<div id="mc"></div>' : ''}<button class="next" id="go" style="width:100%">Start part ${p.n}</button></main>`, examMenu);
  const out = () => E.done.length ? examDone(E) : examMenu(); back = out; $('hm').onclick = out;
  const go = () => { begin(ids, { exam: true, label: p.t, back: out, clock: p.n == 1 ? null : { left: clockFor(p, ids) }, after: r => { E.done.push({ p, res: r.res }); next(); } }); if (run.clock) startClock(); };
  $('go').onclick = p.n == 1 ? () => intro(go, out) : go; if (p.n == 1) micCheck();
}
function micCheck() {
  const m = $('mc'); m.innerHTML = `<h2>Microphone check</h2><div class="rec" id="mr"><button id="mt">Record a short test</button></div>${SR && !phone && !N ? `<label class="chk"><input type="checkbox" id="sr" ${db.sr === 0 ? '' : 'checked'}><span>Turn my speech into text to check the words. The browser may send the sound to its speech service, for example Google in Chrome.</span></label>` : '<p class="mut">Your answers are recorded, and you check them yourself at the end. For automatic checking of the words, use Chrome on a computer.</p>'}`;
  if ($('sr')) $('sr').onchange = e => { db.sr = e.target.checked ? 1 : 0; save(); };
  $('mt').onclick = async () => { const ok = await micOn(); if (!$('mr')) return; if (!ok) { $('mr').innerHTML = '<b>No microphone.</b><p class="mut">Allow the microphone for this page in the browser, then open this screen again. Without it, you can still speak aloud and check yourself.</p>'; return; } $('mr').innerHTML = '<b>Say: “Testing, one, two, three.”</b><div class="lvl"><i id="lv"></i></div>'; record(6, (s, l) => { if ($('lv')) $('lv').style.width = Math.min(100, l * 500) + '%'; }, r => { if (!$('mr')) return; $('mr').innerHTML = `<b>${r.quiet ? 'Nothing was heard. Move closer or choose another microphone.' : 'Recorded.'}</b><div class="row" style="margin-top:12px"><button id="mp">Play it</button><button id="mt2">Again</button></div>`; $('mp').onclick = () => { au.src = r.url; au.play(); }; $('mt2').onclick = micCheck; }); };
}
/** The personal introduction: 25 seconds to prepare, 30 to speak, no points. */
function intro(go, out) {
  run = { ids: ['a0'], k: 0, res: [], exam: true, back: out }; quiet();
  show(`<div class="top"><b>Personal introduction</b><button id="quit">Exit</button></div><main class="wide"><p class="mut">This is not scored. Introduce yourself in 30 seconds after the tone.</p><div class="pass"><p>You could talk about one or more of these:</p><ul><li>Your interests</li><li>Your plans for the future</li><li>Why you are learning English</li><li>Why you chose this test</li></ul></div>${recBox}${foot()}</main>`, leave);
  $('quit').onclick = leave; speak({ prep: 25, max: 30 }, () => { quiet(); go(); });
}
const LETTER = { L: 'Listening', R: 'Reading', S: 'Speaking', W: 'Writing' };
function examDone(E) {
  quiet(); micRelease(); run = null; const all = E.done.flatMap(d => d.res), full = E.done.length == 3, open = all.filter(x => !x.r.m && !x.r.skip).length;
  for (const d of E.done) { const [s, m] = sum(d.res); if (!m) continue; const k = 'x' + d.p.n; if (!d.e) { add(k, { s, m }); d.e = last(k); } else { d.e.s = s; d.e.m = m; save(); } }
  sync(); show(menuTop('Exam result') + `<main class="wide"><h1>Exam result</h1>${open ? `<div class="fa trap">${plural(open, 'speaking answer')} could not be checked by the computer. Open them below, listen to yourself, and choose the score. Your recordings are deleted when you close the app.</div>` : ''}
  ${full ? `<table class="pt"><tr><th>Skill</th><th>Your points</th><th>PTE score for CLB 7</th></tr>${[['L', 60], ['R', 60], ['S', 68], ['W', 69]].map(([k, c]) => `<tr><td><b>${LETTER[k]}</b></td><td><b>${pct(...sum(all.filter(x => SKILL[x.id[0]].includes(k))))}</b></td><td>${c}</td></tr>`).join('')}</table><p class="mut">Your points are a percentage of what this app can check. Pearson turns points into the 10 to 90 scale in its own way and also scores pronunciation, fluency, grammar and vocabulary, so the two columns cannot be compared directly. Use yours to see your weakest skill and your progress.</p>` : ''}
  ${E.done.map(d => `<h2>${d.p.t}: ${pct(...sum(d.res))}</h2>${scoreTable(d.res, [...new Set(d.res.map(x => x.id[0]))])}`).join('')}${full ? '' : '<p class="mut">Practice percentages, not exam scores.</p>'}<h2>Every question</h2>${answerList(all)}</main>`, home);
  $('hm').onclick = home; wireAnswers(all, () => examDone(E));
  on('[data-r]', b => { const x = all[+b.dataset.r]; review(x.id, x.r, { next: () => examDone(E), label: 'Back' }); });
}
function progressTables() {
  const pc = (ids, f) => { const d = ids.filter(last), [s, m] = d.reduce((a, x) => [a[0] + f(x).s, a[1] + f(x).m], [0, 0]); return pct(s, m); }, row = (n, ids) => `<tr><td>${n}</td><td>${ids.filter(last).length} of ${ids.length}</td><td>${pc(ids, x => hist(x)[0])}</td><td>${pc(ids, last)}</td></tr>`, X = PARTS.flatMap(p => hist('x' + p.n).map(h => ({ p, h }))).sort((a, b) => b.h.t - a.h.t).slice(0, 12);
  return `<div id="st0">${X.length ? `<h2>Exams</h2><table class="pt">${X.map(({ p, h }) => `<tr><td>${p.t}</td><td>${new Date(h.t).toLocaleDateString('en-CA', { month: 'short', day: 'numeric' })}</td><td><b>${pct(h.s, h.m)}</b></td></tr>`).join('')}</table>` : ''}${PARTS.map(p => `<h2>${p.t}</h2><table class="pt"><tr><th>Task</th><th>Done</th><th>First</th><th>Last</th></tr>${[...p.k].map(t => row(NAME[t], t == 'd' ? sents() : of(t).map(s => s.id))).join('')}</table>`).join('')}<h2>Spelling</h2><table class="pt">${row('Words', ZIDS())}</table></div>`;
}
addEventListener('beforeunload', e => { if (run && run.exam) e.preventDefault(); });
Object.assign(window.T, { speechScore, letters, same, clockFor, PARTS, RANGE, maxOf, slips, startExam, begin });
Object.defineProperty(window.T, 'run', { get: () => run });
setupWords(); home(); sync(); findPC(); if (N) N.refresh();
