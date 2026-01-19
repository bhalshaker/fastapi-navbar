/* static/js/main.js */
const initSidebarToggle = () => {
  const btn = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("sidebar");
  if (btn && sidebar) {
    btn.onclick = () => sidebar.classList.toggle("collapsed");
  }
};

// Initialize on first load
document.addEventListener("DOMContentLoaded", initSidebarToggle);

// Re-initialize after HTMX swaps content
document.addEventListener("htmx:afterSwap", (event) => {
  initSidebarToggle();
});
