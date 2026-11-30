// A 1-5 scale picker, e.g. for mood, energy and anxiety.
export default function Scale({ label, value, onChange, low, high }) {
  return (
    <fieldset className="scale">
      <legend>{label}</legend>
      <div className="scale-buttons">
        {[1, 2, 3, 4, 5].map((n) => (
          <button
            type="button"
            key={n}
            className={value === n ? "scale-btn selected" : "scale-btn"}
            onClick={() => onChange(n)}
            aria-pressed={value === n}
          >
            {n}
          </button>
        ))}
      </div>
      <div className="scale-labels">
        <span>{low}</span>
        <span>{high}</span>
      </div>
    </fieldset>
  );
}
