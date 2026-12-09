(() => {
  const root = document.querySelector('[data-carousel]');
  if (!root) return;
  const track = root.querySelector('.gallery-jlpt');
  const slides = [...track.querySelectorAll('.shot')];
  const controls = root.querySelector('.carousel-controls');
  const previous = root.querySelector('[data-previous]');
  const next = root.querySelector('[data-next]');
  const dots = root.querySelector('.carousel-dots');
  const count = root.querySelector('.carousel-count');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let positions = [];
  let active = 0;
  let destination = null;
  let frame = 0;
  let settleTimer;

  function update() {
    active = positions.reduce((best, position, index) =>
      Math.abs(position - track.scrollLeft) < Math.abs(positions[best] - track.scrollLeft) ? index : best, 0);
    previous.disabled = active === 0;
    next.disabled = active === positions.length - 1;
    [...dots.children].forEach((dot, index) => {
      if (index === active) dot.setAttribute('aria-current', 'true');
      else dot.removeAttribute('aria-current');
    });
    const bounds = track.getBoundingClientRect();
    const visible = slides.map((slide, index) => ({ rect: slide.getBoundingClientRect(), index }))
      .filter(({ rect }) => rect.left >= bounds.left - 3 && rect.right <= bounds.right + 3);
    if (visible.length) {
      const first = visible[0].index + 1;
      const last = visible[visible.length - 1].index + 1;
      count.textContent = `${first === last ? first : `${first}–${last}`} / ${slides.length}`;
    }
  }

  function goTo(index) {
    destination = Math.max(0, Math.min(index, positions.length - 1));
    track.scrollTo({ left: positions[destination], behavior: reducedMotion.matches ? 'instant' : 'smooth' });
  }

  function measure() {
    const origin = slides[0].getBoundingClientRect().left;
    const maximum = track.scrollWidth - track.clientWidth;
    positions = slides.map(slide => Math.min(maximum, slide.getBoundingClientRect().left - origin))
      .filter((position, index, all) => index === 0 || Math.abs(position - all[index - 1]) > 3);
    if (dots.children.length !== positions.length) {
      dots.replaceChildren(...positions.map((position, index) => {
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.className = 'carousel-dot';
        dot.setAttribute('aria-label', `${index + 1}: ${slides[index].querySelector('figcaption').textContent}`);
        dot.setAttribute('aria-controls', track.id);
        dot.addEventListener('click', () => goTo(index));
        return dot;
      }));
    }
    destination = null;
    controls.hidden = positions.length < 2;
    update();
  }

  previous.addEventListener('click', () => goTo((destination ?? active) - 1));
  next.addEventListener('click', () => goTo((destination ?? active) + 1));
  track.addEventListener('keydown', event => {
    const keys = { ArrowLeft: active - 1, ArrowRight: active + 1, Home: 0, End: positions.length - 1 };
    if (!(event.key in keys)) return;
    event.preventDefault();
    goTo(keys[event.key]);
  });
  for (const type of ['pointerdown', 'wheel']) track.addEventListener(type, () => { destination = null; }, { passive: true });
  track.addEventListener('scroll', () => {
    if (!frame) frame = requestAnimationFrame(() => { frame = 0; update(); });
    clearTimeout(settleTimer);
    settleTimer = setTimeout(() => { destination = null; update(); }, 180);
  }, { passive: true });
  new ResizeObserver(measure).observe(track);
  measure();
})();
