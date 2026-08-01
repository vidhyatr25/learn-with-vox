/* ============================================================
   Learn with Vox — LESSON APP controller
   Step-by-step + jump-anywhere navigation, with progress saved
   to localStorage (per lesson id). Call Vox.initLesson('01').
   ============================================================ */
window.Vox = (function () {
  function initLesson(lessonId) {
    const screens = [...document.querySelectorAll('.screen')];
    const navs = [...document.querySelectorAll('.snav')];
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const markGot = document.getElementById('markGot');
    const markRev = document.getElementById('markRev');
    const meter = document.getElementById('meter');
    const burger = document.getElementById('burger');
    const side = document.getElementById('side');
    const KEY = 'vox-progress-' + lessonId;

    let state = {}; // {stepIndex: 'done'|'revise'}
    try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { state = {}; }
    let cur = 0;

    function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }

    function paintNav() {
      navs.forEach((n, i) => {
        n.classList.toggle('active', i === cur);
        n.classList.toggle('done', state[i] === 'done');
        n.classList.toggle('revise', state[i] === 'revise');
        const mk = n.querySelector('.mk');
        if (mk) mk.textContent = state[i] === 'done' ? '✓' : state[i] === 'revise' ? '↻' : '';
      });
      const done = Object.values(state).filter(v => v === 'done').length;
      if (meter) meter.style.width = (done / screens.length * 100) + '%';
    }

    function show(i, push) {
      cur = Math.max(0, Math.min(i, screens.length - 1));
      screens.forEach((s, k) => s.classList.toggle('show', k === cur));
      prevBtn.disabled = cur === 0;
      nextBtn.textContent = cur === screens.length - 1 ? 'Finish ✓' : 'Next →';
      // reflect this step's mark state on the buttons
      markGot.classList.toggle('active', state[cur] === 'done');
      markRev.classList.toggle('active', state[cur] === 'revise');
      paintNav();
      if (push !== false) location.hash = 'step-' + cur;
      document.querySelector('.stage').scrollTo({ top: 0, behavior: 'smooth' });
      window.scrollTo({ top: 0, behavior: 'smooth' });
      if (side) side.classList.remove('open');
    }

    navs.forEach((n, i) => n.addEventListener('click', () => show(i)));
    prevBtn.addEventListener('click', () => show(cur - 1));
    nextBtn.addEventListener('click', () => {
      // advancing past a step auto-marks it seen (done) unless flagged revise
      if (!state[cur]) { state[cur] = 'done'; save(); }
      if (cur === screens.length - 1) { paintNav(); return; }
      show(cur + 1);
    });
    markGot.addEventListener('click', () => {
      state[cur] = state[cur] === 'done' ? undefined : 'done';
      if (state[cur] === undefined) delete state[cur];
      save(); show(cur, false);
    });
    markRev.addEventListener('click', () => {
      state[cur] = state[cur] === 'revise' ? undefined : 'revise';
      if (state[cur] === undefined) delete state[cur];
      save(); show(cur, false);
    });
    if (burger) burger.addEventListener('click', () => side.classList.toggle('open'));

    // keyboard arrows
    addEventListener('keydown', e => {
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
      if (e.code === 'ArrowRight') nextBtn.click();
      if (e.code === 'ArrowLeft') show(cur - 1);
    });

    // deep-link: open at #step-N if present
    const m = (location.hash.match(/step-(\d+)/));
    show(m ? parseInt(m[1]) : 0, false);
    paintNav();
  }
  return { initLesson };
})();
