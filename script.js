const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');
const slides = [...document.querySelectorAll('.carousel-slide')];
const status = document.querySelector('.current-slide');
const navLinks = [...document.querySelectorAll('.main-nav a')];
const loader = document.querySelector('.site-loader');
const weeklyPrasadam = [
  { day: 'Sunday', item: 'Poornam Burelu', note: 'Golden lentil-and-jaggery sweets, made for a slow Sunday.' },
  { day: 'Monday', item: 'Curd Rice', note: 'Cooling, comforting, and served with a gentle tempering.' },
  { day: 'Tuesday', item: 'Jaggery Rice', note: 'A softly sweet offering with the warmth of jaggery.' },
  { day: 'Wednesday', item: 'Semiya', note: 'Light, fragrant semiya prepared with simple care.' },
  { day: 'Thursday', item: 'Pulihora', note: 'Tangy tamarind rice with a bright, fragrant tempering.' },
  { day: 'Friday', item: 'Coconut Rice', note: 'Fresh coconut, curry leaves, and a gentle golden crunch.' },
  { day: 'Saturday', item: 'Boondhi', note: 'A sweet little handful of joy, made fresh for the day.' },
];

window.addEventListener('load', () => {
  window.setTimeout(() => loader.classList.add('is-hidden'), 850);
});

const todaysPrasadam = weeklyPrasadam[new Date().getDay()];
document.querySelector('[data-day-name]').textContent = todaysPrasadam.day;
document.querySelector('[data-prasadam-name]').textContent = todaysPrasadam.item;
document.querySelector('[data-prasadam-note]').textContent = todaysPrasadam.note;

toggle.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', open);
  toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
});

nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
  nav.classList.remove('open');
  toggle.setAttribute('aria-expanded', 'false');
}));

let activeSlide = 0;
setInterval(() => {
  slides[activeSlide].classList.remove('active');
  activeSlide = (activeSlide + 1) % slides.length;
  slides[activeSlide].classList.add('active');
  status.textContent = String(activeSlide + 1).padStart(2, '0');
}, 3600);

const revealObserver = new IntersectionObserver((entries) => entries.forEach((entry) => {
  if (entry.isIntersecting) entry.target.classList.add('visible');
}), { threshold: 0.14 });
document.querySelectorAll('.reveal').forEach((element) => revealObserver.observe(element));

const sectionObserver = new IntersectionObserver((entries) => entries.forEach((entry) => {
  if (!entry.isIntersecting) return;
  navLinks.forEach((link) => link.classList.toggle('active', link.getAttribute('href') === `#${entry.target.id}`));
}), { rootMargin: '-40% 0px -50% 0px' });
document.querySelectorAll('main section[id]').forEach((section) => sectionObserver.observe(section));

const menuTabs = [...document.querySelectorAll('.menu-tab')];
const menuCategories = [...document.querySelectorAll('[data-menu-category]')];
menuTabs.forEach((tab) => tab.addEventListener('click', () => {
  const target = tab.dataset.menuTarget;
  menuTabs.forEach((button) => {
    const selected = button === tab;
    button.classList.toggle('is-active', selected);
    button.setAttribute('aria-selected', selected);
  });
  menuCategories.forEach((category) => {
    const selected = category.dataset.menuCategory === target;
    category.hidden = !selected;
    category.classList.toggle('is-active', selected);
  });
}));
