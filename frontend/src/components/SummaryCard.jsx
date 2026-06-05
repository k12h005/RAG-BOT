export default function SummaryCard({ summary }) {
  return (
    <div className="summary-card">
      <h3>📋 Document Summary</h3>
      <div className="summary-text">{summary}</div>
    </div>
  );
}
