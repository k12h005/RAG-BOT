import { useState } from 'react';

export default function ChatInput({ onSend, disabled }) {
  const [text, setText] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!text.trim() || disabled) return;
    onSend(text.trim());
    setText('');
  };

  return (
    <form className="input-area" onSubmit={handleSubmit}>
      <input
        id="chat-input"
        type="text"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Ask a question about your PDF…"
        disabled={disabled}
        autoComplete="off"
      />
      <button className="send-btn" type="submit" disabled={disabled || !text.trim()}>
        <span>Send</span> ➤
      </button>
    </form>
  );
}
