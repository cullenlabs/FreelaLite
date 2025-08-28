
// Minimal client-side UX helpers
document.addEventListener('click', (e) => {
  if (e.target.matches('[data-confirm]')) {
    if (!confirm(e.target.getAttribute('data-confirm'))) {
      e.preventDefault();
    }
  }
});
