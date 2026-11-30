import { useEffect, useState } from "react";
import { api } from "../api.js";
import Scale from "./Scale.jsx";

const EMPTY = { mood: 3, energy: 3, anxiety: 3, sleep_hours: "", note: "" };
const MOOD_EMOJI = { 1: "😞", 2: "🙁", 3: "😐", 4: "🙂", 5: "😄" };

export default function CheckIn() {
  const [form, setForm] = useState(EMPTY);
  const [history, setHistory] = useState([]);
  const [status, setStatus] = useState("");

  const load = () => api.getMoods().then(setHistory).catch(() => setStatus("Could not load check-ins. Is the backend running?"));
  useEffect(() => { load(); }, []);

  const update = (field) => (value) => setForm({ ...form, [field]: value });

  async function submit(event) {
    event.preventDefault();
    try {
      await api.addMood({
        ...form,
        sleep_hours: form.sleep_hours === "" ? null : Number(form.sleep_hours),
        note: form.note || null,
      });
      setForm(EMPTY);
      setStatus("Saved. Thank you for checking in. 💛");
      load();
    } catch {
      setStatus("Could not save. Please try again.");
    }
  }

  return (
    <section>
      <h2>How are you right now?</h2>
      <form onSubmit={submit} className="card">
        <Scale label="Mood" value={form.mood} onChange={update("mood")} low="very low" high="very good" />
        <Scale label="Energy" value={form.energy} onChange={update("energy")} low="exhausted" high="energized" />
        <Scale label="Anxiety" value={form.anxiety} onChange={update("anxiety")} low="calm" high="very anxious" />

        <label>
          Hours of sleep (optional)
          <input type="number" min="0" max="24" step="0.5" value={form.sleep_hours}
                 onChange={(e) => update("sleep_hours")(e.target.value)} />
        </label>
        <label>
          A short note (optional)
          <input type="text" maxLength={500} placeholder="What happened today?"
                 value={form.note} onChange={(e) => update("note")(e.target.value)} />
        </label>
        <button type="submit" className="primary">Save check-in</button>
        {status && <p className="status">{status}</p>}
      </form>

      <h3>Recent check-ins</h3>
      {history.length === 0 && <p className="muted">No check-ins yet.</p>}
      <ul className="history">
        {history.map((m) => (
          <li key={m.id} className="card small">
            <span className="emoji">{MOOD_EMOJI[m.mood]}</span>
            <div>
              <strong>{new Date(m.created_at).toLocaleString()}</strong>
              <div className="muted">Mood {m.mood} · Energy {m.energy} · Anxiety {m.anxiety}
                {m.sleep_hours != null && ` · Sleep ${m.sleep_hours}h`}</div>
              {m.note && <div>{m.note}</div>}
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}
