/* ============================================================
   Learn with Vox — shared episode behaviour
   Call Vox.initEpisode() at the bottom of any episode page.
   Provides: progress bar, scroll-reveal, and a Scroll/Play toggle.
   ============================================================ */
window.Vox = (function () {
  function progressBar() {
    const prog = document.getElementById('prog');
    if (!prog) return;
    addEventListener('scroll', () => {
      const h = document.documentElement;
      prog.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + '%';
    }, { passive: true });
  }

  function reveals() {
    const io = new IntersectionObserver((es) => {
      es.forEach(e => { if (e.isIntersecting) e.target.classList.add('in'); });
    }, { threshold: 0.18 });
    document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  }

  /* ===== YouTube-style player: chapters, scrubber, captions, play/pause ===== */
  function player() {
    const bar = document.getElementById('vox-player');
    if (!bar) return;
    const scenes = [...document.querySelectorAll('header, section.step, footer')];
    // per-scene caption + duration (seconds). data-cap / data-secs on the element override defaults.
    const chapters = scenes.map((el, i) => ({
      el,
      title: el.dataset.chapter || (el.querySelector('h2')?.textContent) || (i === 0 ? 'Intro' : 'Outro'),
      cap: el.dataset.cap || '',
      secs: parseFloat(el.dataset.secs) || (i === 0 ? 5 : 7),
    }));
    const total = chapters.reduce((s, c) => s + c.secs, 0);

    let playing = false, cur = 0, elapsedInScene = 0, raf = null, last = 0;

    const btnPlay = bar.querySelector('.pl-play');
    const btnPrev = bar.querySelector('.pl-prev');
    const btnNext = bar.querySelector('.pl-next');
    const fill = bar.querySelector('.pl-fill');
    const capEl = document.getElementById('vox-caption');
    const capText = capEl.querySelector('.cap-text');
    const capChap = capEl.querySelector('.cap-chapter');
    const timeEl = bar.querySelector('.pl-time');
    const track = bar.querySelector('.pl-track');

    // build chapter ticks
    let acc = 0;
    chapters.forEach((c, i) => {
      if (i === 0) return;
      acc += chapters[i - 1].secs;
      const tick = document.createElement('span');
      tick.className = 'pl-tick';
      tick.style.left = (acc / total * 100) + '%';
      track.appendChild(tick);
    });

    function fmt(s) { s = Math.round(s); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
    function elapsedTotal() { return chapters.slice(0, cur).reduce((s, c) => s + c.secs, 0) + elapsedInScene; }

    function showScene(i, scroll = true) {
      cur = Math.max(0, Math.min(i, chapters.length - 1));
      elapsedInScene = 0;
      const c = chapters[cur];
      if (scroll) c.el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      capChap.textContent = c.title;
      capText.textContent = c.cap;
      capEl.classList.toggle('empty', !c.cap);
    }
    function render() {
      fill.style.width = (elapsedTotal() / total * 100) + '%';
      timeEl.textContent = fmt(elapsedTotal()) + ' / ' + fmt(total);
    }
    function loop(t) {
      if (!playing) return;
      if (!last) last = t;
      const dt = (t - last) / 1000; last = t;
      elapsedInScene += dt;
      if (elapsedInScene >= chapters[cur].secs) {
        if (cur >= chapters.length - 1) { pause(); render(); return; }
        showScene(cur + 1);
      }
      render();
      raf = requestAnimationFrame(loop);
    }
    function play() {
      playing = true; last = 0; bar.classList.add('playing'); capEl.classList.add('show');
      btnPlay.textContent = '⏸';
      if (elapsedTotal() >= total - 0.1) showScene(0);
      raf = requestAnimationFrame(loop);
    }
    function pause() { playing = false; cancelAnimationFrame(raf); bar.classList.remove('playing'); btnPlay.textContent = '▶'; }

    btnPlay.onclick = () => playing ? pause() : play();
    btnPrev.onclick = () => showScene(cur - 1);
    btnNext.onclick = () => showScene(cur + 1);
    // scrub
    track.onclick = (e) => {
      const r = track.getBoundingClientRect();
      const pct = (e.clientX - r.left) / r.width;
      let target = pct * total, a = 0, idx = 0;
      for (let i = 0; i < chapters.length; i++) { if (a + chapters[i].secs > target) { idx = i; break; } a += chapters[i].secs; }
      showScene(idx); render();
    };
    // keyboard: space play/pause, arrows skip
    addEventListener('keydown', e => {
      if (e.code === 'Space') { e.preventDefault(); playing ? pause() : play(); }
      if (e.code === 'ArrowRight') showScene(cur + 1);
      if (e.code === 'ArrowLeft') showScene(cur - 1);
    });
    // big hero play button
    const heroPlay = document.getElementById('hero-play');
    if (heroPlay) heroPlay.onclick = () => { showScene(0); play(); };

    showScene(0, false); render();
  }

  function initEpisode() { progressBar(); reveals(); player(); }
  return { initEpisode };
})();
