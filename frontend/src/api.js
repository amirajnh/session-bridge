// Small helper for talking to the FastAPI backend.

async function request(path, options = {}) {
  const response = await fetch(`/api${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!response.ok) {
    throw new Error(`Request failed (${response.status})`);
  }
  return response.status === 204 ? null : response.json();
}

export const api = {
  getMoods: () => request("/moods"),
  addMood: (data) => request("/moods", { method: "POST", body: JSON.stringify(data) }),
  getJournal: () => request("/journal"),
  addJournal: (data) => request("/journal", { method: "POST", body: JSON.stringify(data) }),
  setShared: (id, share) => request(`/journal/${id}/share?share=${share}`, { method: "PATCH" }),
  deleteJournal: (id) => request(`/journal/${id}`, { method: "DELETE" }),
  getSessionPrep: () => request("/session-prep"),
};
