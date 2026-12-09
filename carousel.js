(() => {
  const root = document.querySelector('[data-carousel]');
  if (!root) return;
  const track = root.querySelector('.gallery-jlpt');
  const slides = [...track.querySelectorAll('.shot')];
  const controls = root.querySelector('.carousel-controls');
  const previous = root.querySelector('[data-previous]');
  const next = root.querySelector('[data-next]');
  const status = root.querySelector('.carousel-status');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let positions = [];
  let active = 0;
  let destination = null;
  let frame = 0;
  let settleTimer;
  let drag = null;

  function update() {
    active = positions.reduce((best, position, index) =>
      Math.abs(position - track.scrollLeft) < Math.abs(positions[best] - track.scrollLeft) ? index : best, 0);
    previous.disabled = active === 0;
    next.disabled = active === positions.length - 1;
    const bounds = track.getBoundingClientRect();
    const visible = slides.map((slide, index) => ({ rect: slide.getBoundingClientRect(), index }))
      .filter(({ rect }) => rect.left >= bounds.left - 3 && rect.right <= bounds.right + 3);
    const description = visible.map(({ index }) => slides[index].querySelector('figcaption').textContent).join(', ');
    if (description && status.textContent !== description) status.textContent = description;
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
  track.addEventListener('pointerdown', event => {
    destination = null;
    if (event.pointerType !== 'mouse' || event.button !== 0) return;
    event.preventDefault();
    track.scrollTo({ left: track.scrollLeft, behavior: 'instant' });
    drag = { pointerId: event.pointerId, x: event.clientX, scrollLeft: track.scrollLeft, moved: false };
    track.classList.add('is-dragging');
    track.setPointerCapture(event.pointerId);
    if (document.activeElement === track) track.blur();
  });
  track.addEventListener('pointermove', event => {
    if (!drag || event.pointerId !== drag.pointerId) return;
    const distance = event.clientX - drag.x;
    if (Math.abs(distance) > 4) drag.moved = true;
    if (!drag.moved) return;
    event.preventDefault();
    track.scrollLeft = drag.scrollLeft - distance;
  });
  function finishDrag(event) {
    if (!drag || (event.pointerId !== undefined && event.pointerId !== drag.pointerId)) return;
    const { pointerId, moved } = drag;
    drag = null;
    update();
    const nearest = active;
    track.classList.remove('is-dragging');
    if (track.hasPointerCapture(pointerId)) track.releasePointerCapture(pointerId);
    if (moved) goTo(nearest);
  }
  for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) track.addEventListener(type, finishDrag);
  window.addEventListener('blur', finishDrag);
  track.addEventListener('dragstart', event => event.preventDefault());
  track.addEventListener('wheel', () => { destination = null; }, { passive: true });
  track.addEventListener('scroll', () => {
    if (!frame) frame = requestAnimationFrame(() => { frame = 0; update(); });
    clearTimeout(settleTimer);
    settleTimer = setTimeout(() => { destination = null; update(); }, 180);
  }, { passive: true });
  new ResizeObserver(measure).observe(track);
  measure();
})();
