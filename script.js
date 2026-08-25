// PitchBook front-end scripts
document.addEventListener('DOMContentLoaded', () => {
  // Highlight the current page in any .pb-navbar
  const path = window.location.pathname;
  document.querySelectorAll('.pb-navbar .nav-link').forEach((link) => {
    if (link.getAttribute('href') === path) {
      link.classList.add('active');
    }
  });
});
