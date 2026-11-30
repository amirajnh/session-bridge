import { useState } from "react";
import CheckIn from "./components/CheckIn.jsx";
import Journal from "./components/Journal.jsx";
import SessionPrep from "./components/SessionPrep.jsx";
import CrisisFooter from "./components/CrisisFooter.jsx";

const TABS = [
  { id: "checkin", label: "🌤️ Check-in" },
  { id: "journal", label: "📓 Journal" },
  { id: "prep", label: "🗂️ Session prep" },
];

export default function App() {
  const [tab, setTab] = useState("checkin");

  return (
    <div className="app">
      <header>
        <h1>SessionBridge</h1>
        <p className="tagline">Keep track of your days between therapy sessions.</p>
        <nav>
          {TABS.map((t) => (
            <button
              key={t.id}
              className={tab === t.id ? "tab active" : "tab"}
              onClick={() => setTab(t.id)}
            >
              {t.label}
            </button>
          ))}
        </nav>
      </header>

      <main>
        {tab === "checkin" && <CheckIn />}
        {tab === "journal" && <Journal />}
        {tab === "prep" && <SessionPrep />}
      </main>

      <CrisisFooter />
    </div>
  );
}
