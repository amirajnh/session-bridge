// Shown on every page. SessionBridge supports therapy; it is not an emergency service.
export default function CrisisFooter() {
  return (
    <footer className="crisis">
      <strong>In crisis or thinking about hurting yourself?</strong> Please reach out now:
      Emergency <a href="tel:112">112</a> · TelefonSeelsorge (24/7, free){" "}
      <a href="tel:08001110111">0800 111 0 111</a>
      <div className="muted">SessionBridge supports your therapy. It does not replace it.</div>
    </footer>
  );
}
