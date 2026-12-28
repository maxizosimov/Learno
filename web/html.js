/** Text that is safe to put in HTML. */
export const escapeHtml = (s) =>
  String(s).replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch]);

/** Minutes and seconds, such as 4:05. */
export const formatClock = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, "0")}`;

// Settings kept in this browser.
export const getSetting = (key, fallback = "") => {
  try { return localStorage.getItem(`learno:${key}`) ?? fallback; } catch { return fallback; }
};
export const setSetting = (key, value) => {
  try { localStorage.setItem(`learno:${key}`, value); } catch {}
};
