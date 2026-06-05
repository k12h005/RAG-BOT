export default function ChatMessages({ messages, loading, messagesEndRef }) {
  return (
    <div className="messages">
      {messages.map((msg, i) => (
        <div key={i} className={`message ${msg.role}`}>
          <div className="message-label">
            {msg.role === 'user' ? 'You' : msg.role === 'bot' ? 'Assistant' : 'Error'}
          </div>
          {msg.text}
        </div>
      ))}

      {loading && (
        <div className="typing-indicator">
          <div className="typing-dot" />
          <div className="typing-dot" />
          <div className="typing-dot" />
        </div>
      )}

      <div ref={messagesEndRef} />
    </div>
  );
}
