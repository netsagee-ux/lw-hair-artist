'use strict';

const one = (selector, root = document) => root.querySelector(selector);
const all = (selector, root = document) => [...root.querySelectorAll(selector)];
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const header = one('.header');
function syncHeader() {
  header.classList.toggle('scrolled', window.scrollY > 30);
}
syncHeader();
window.addEventListener('scroll', syncHeader, { passive: true });

const menu = one('#site-menu');
const menuButton = one('.menu-button');
menuButton.addEventListener('click', () => {
  menu.showModal();
  menuButton.setAttribute('aria-expanded', 'true');
  one('[data-close]', menu).focus();
});
menu.addEventListener('close', () => menuButton.setAttribute('aria-expanded', 'false'));
for (const dialog of all('dialog')) {
  one('[data-close]', dialog).addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right ||
        event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
  });
}

const hero = one('.hero');
if (hero) {
  const slides = all('.hero-frame', hero);
  let selected = 0;
  let visible = true;
  let timer;
  function startSlides() {
    clearInterval(timer);
    if (!visible || reducedMotion.matches || document.hidden) return;
    timer = setInterval(() => {
      slides[selected].classList.remove('active');
      selected = (selected + 1) % slides.length;
      const current = slides[selected];
      current.classList.add('active');
      one('#slide-name').textContent = current.dataset.title;
      one('#slide-category').textContent = current.dataset.type;
    }, 8000);
  }
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    startSlides();
  }).observe(hero);
  reducedMotion.addEventListener('change', startSlides);
  document.addEventListener('visibilitychange', startSlides);
  startSlides();
}

const rail = one('.rail');
if (rail) {
  const original = one('.rail-set', rail);
  const duplicate = original.cloneNode(true);
  duplicate.setAttribute('aria-hidden', 'true');
  all('a', duplicate).forEach(link => link.tabIndex = -1);
  original.after(duplicate);
  let cycleWidth = 0;
  let firstCardStart = 0;
  let position = 0;
  let inView = false;
  let touching = false;
  let holdUntil = 0;
  let lastFrame = 0;
  let animation = 0;
  function measure() {
    cycleWidth = duplicate.offsetLeft - original.offsetLeft;
    firstCardStart = original.getBoundingClientRect().left - rail.getBoundingClientRect().left + rail.scrollLeft;
    position = rail.scrollLeft;
  }
  function tick(now) {
    animation = 0;
    if (!inView || reducedMotion.matches || document.hidden || document.querySelector('dialog[open]')) return;
    const focused = rail.contains(document.activeElement) && document.activeElement.matches(':focus-visible');
    if (!touching && !focused && now > holdUntil && cycleWidth > 0) {
      const delta = lastFrame ? Math.min(now - lastFrame, 1000) : 0;
      position += delta * .032;
      if (position >= firstCardStart + cycleWidth) position -= cycleWidth;
      rail.scrollLeft = position;
    } else {
      position = rail.scrollLeft;
    }
    lastFrame = now;
    animation = requestAnimationFrame(tick);
  }
  function restart() {
    cancelAnimationFrame(animation);
    lastFrame = 0;
    position = rail.scrollLeft;
    animation = requestAnimationFrame(tick);
  }
  function hold() { holdUntil = performance.now() + 1500; }
  rail.addEventListener('pointerdown', () => { touching = true; });
  function release() {
    if (touching) { touching = false; hold(); }
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  rail.addEventListener('wheel', hold, { passive: true });
  rail.addEventListener('keydown', hold);
  new ResizeObserver(measure).observe(original);
  new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; restart(); }).observe(rail);
  for (const dialog of all('dialog')) {
    dialog.addEventListener('close', restart);
  }
  document.addEventListener('visibilitychange', restart);
  reducedMotion.addEventListener('change', restart);
  measure();
}

const filters = one('.filters');
if (filters) {
  const items = all('.portfolio-grid .look-card');
  filters.addEventListener('click', event => {
    const button = event.target.closest('[data-filter]');
    if (!button) return;
    const category = button.dataset.filter;
    for (const choice of all('button', filters)) choice.setAttribute('aria-pressed', String(choice === button));
    let count = 0;
    for (const item of items) {
      item.hidden = category !== 'All looks' && item.dataset.category !== category;
      if (!item.hidden) count++;
    }
    one('#gallery-count').textContent = count + (count === 1 ? ' look shown' : ' looks shown');
  });
}

const detail = one('#look-detail');
if (detail) {
  const photo = one('#detail-photo');
  const compare = one('#compare-switch');
  let chosen;
  function stage(value) {
    const original = one('img', chosen);
    photo.src = value === 'before' ? 'assets/blended-blonde-before.webp' : original.src;
    photo.alt = value === 'before' ? 'The original darker blonde before the colour and finish' : original.alt;
    all('button', compare).forEach(button => button.setAttribute('aria-pressed', String(button.dataset.stage === value)));
  }
  document.addEventListener('click', event => {
    const link = event.target.closest('.card-link');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    chosen = link.closest('.look-card');
    one('#detail-title').textContent = one('h3', chosen).textContent;
    one('#detail-category').textContent = chosen.dataset.category;
    one('#detail-description').textContent = chosen.dataset.description;
    one('#detail-enquiry').href = link.href;
    compare.hidden = chosen.dataset.slug !== 'blended-blonde';
    stage('after');
    detail.showModal();
    one('[data-close]', detail).focus({ preventScroll: true });
  });
  compare.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (button) stage(button.dataset.stage);
  });
}

const form = one('#enquiry');
if (form) {
  const topic = one('#topic');
  const favourite = one('#favourite');
  const requested = new URLSearchParams(location.search).get('service');
  if ([...topic.options].some(option => option.value === requested)) topic.value = requested;
  form.addEventListener('submit', () => {
    const message = ['Hi Lucy, I’d love to arrange a hair consultation.'];
    if (topic.value) message.push('I’m interested in ' + topic.selectedOptions[0].text.toLowerCase() + '.');
    if (favourite.value) message.push('My favourite look is ' + favourite.selectedOptions[0].text + '.');
    const note = one('#note').value.trim();
    if (note) message.push(note);
    message.push('Could we chat about the options?');
    form.elements.text.value = message.join(' ');
  });
}
