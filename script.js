document.getElementById('year').textContent = new Date().getFullYear();

const menuToggle = document.getElementById('menu-toggle');
const nav = document.getElementById('nav');

menuToggle?.addEventListener('click', () => {
  nav.classList.toggle('open');
});

// Close mobile nav on link click
nav?.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => nav.classList.remove('open'));
});
