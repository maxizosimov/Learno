// Your attempts: in the database when Learno runs from server.py, otherwise in this browser.
const KEY = "learno:attempts";
const MAX_LOCAL = 1000;
let server; // promise: is server.py answering?

export function hasServer() {
  server ??= fetch("api/status")
    .then(async (res) => res.ok && typeof (await res.json()).bank === "boolean")
    .catch(() => false);
  return server;
}

function readLocal() {
  try { return JSON.parse(localStorage.getItem(KEY) ?? "[]"); } catch { return []; }
}

export async function listAttempts() {
  if (!(await hasServer())) return readLocal();
  const res = await fetch("api/attempts");
  if (!res.ok) throw new Error(`Couldn't read your progress: HTTP ${res.status}`);
  return res.json();
}

/** Save an attempt, replacing an earlier version with the same id. Resolves to whether it worked. */
export async function saveAttempt(attempt) {
  try {
    if (await hasServer()) {
      const res = await fetch("api/attempts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(attempt),
      });
      return res.ok;
    }
    const rest = readLocal().filter((a) => a.id !== attempt.id);
    localStorage.setItem(KEY, JSON.stringify([...rest, attempt].slice(-MAX_LOCAL)));
    return true;
  } catch {
    return false;
  }
}
