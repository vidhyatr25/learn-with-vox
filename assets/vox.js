/* ============================================================
   Learn with Vox — shared lesson behaviour
   Call Vox.initEpisode() at the bottom of any lesson page.
   Provides: top progress bar, scroll-reveal, and the left
   step-rail that tracks which lesson phase you're in.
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
    }, { threshold: 0.15 });
    document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  }

  /* Left rail: one dot per section with id="sN". Clicking scrolls to it;
     scrolling highlights the active one. Labels come from the section's
     .phase text (or "Intro" for the hero). */
  function rail() {
    const rail = document.getElementById('rail');
    if (!rail) return;
    const sections = [...document.querySelectorAll('[id^="s"]')].filter(el => /^s\d+$/.test(el.id));
    if (!sections.length) return;

    sections.forEach((sec, i) => {
      const a = document.createElement('a');
      a.href = '#' + sec.id;
      const phase = sec.querySelector('.phase');
      let label = i === 0 ? 'Start'
        : phase ? phase.textContent.replace(/·.*/, '').replace(/STEP\s*\d+/i, '').trim() || phase.textContent.trim()
        : 'Section ' + i;
      // prefer the readable part after the middot if present
      if (phase && phase.textContent.includes('·')) label = phase.textContent.split('·').pop().trim();
      a.innerHTML = '<span class="tip">' + label + '</span>';
      a.addEventListener('click', (e) => { e.preventDefault(); sec.scrollIntoView({ behavior: 'smooth' }); });
      rail.appendChild(a);
    });

    const dots = [...rail.children];
    const io = new IntersectionObserver((es) => {
      es.forEach(e => {
        if (!e.isIntersecting) return;
        const idx = sections.indexOf(e.target);
        dots.forEach((d, i) => d.classList.toggle('active', i === idx));
      });
    }, { threshold: 0.5, rootMargin: '-20% 0px -40% 0px' });
    sections.forEach(s => io.observe(s));
    if (dots[0]) dots[0].classList.add('active');
  }

  function initEpisode() { progressBar(); reveals(); rail(); }
  return { initEpisode };
})();
