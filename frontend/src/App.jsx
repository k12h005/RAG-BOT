import { useState, useRef, useEffect } from 'react';
import { uploadPDF, getSummary, sendMessage } from './api';
import UploadZone from './components/UploadZone';
import SummaryCard from './components/SummaryCard';
import ChatMessages from './components/ChatMessages';
import ChatInput from './components/ChatInput';

export default function App() {
  const [fileInfo, setFileInfo] = useState(null);
  const [summary, setSummary] = useState('');
  const [messages, setMessages] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [summarizing, setSummarizing] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, chatLoading]);

  const handleUpload = async (file) => {
    setUploading(true);
    setSummary('');
    setMessages([]);
    setFileInfo(null);

    try {
      const res = await uploadPDF(file);
      setFileInfo({ name: file.name, pages: res.pages, chunks: res.chunks });

      // Auto-generate summary
      setSummarizing(true);
      const sumRes = await getSummary();
      setSummary(sumRes.summary);
    } catch (err) {
      setMessages([{ role: 'error', text: err.message }]);
    } finally {
      setUploading(false);
      setSummarizing(false);
    }
  };

  const handleSend = async (text) => {
    if (!text.trim() || chatLoading) return;

    const userMsg = { role: 'user', text };
    setMessages((prev) => [...prev, userMsg]);
    setChatLoading(true);

    try {
      const res = await sendMessage(text);
      setMessages((prev) => [...prev, { role: 'bot', text: res.answer }]);
    } catch (err) {
      setMessages((prev) => [...prev, { role: 'error', text: err.message }]);
    } finally {
      setChatLoading(false);
    }
  };

  const pdfReady = fileInfo && !uploading;

  return (
    <div className="app">
      <header className="header">
        <span className="header-icon">📄</span>
        <h1>PDF RAG Chatbot</h1>
      </header>

      <UploadZone onUpload={handleUpload} uploading={uploading} />

      {fileInfo && (
        <div className="file-info">
          <span className="name">✅ {fileInfo.name}</span>
          <span className="meta">{fileInfo.pages} pages · {fileInfo.chunks} chunks</span>
        </div>
      )}

      {uploading && (
        <div className="loading-overlay">
          <div className="spinner" />
          <p>Processing PDF…</p>
        </div>
      )}

      {summarizing && !uploading && (
        <div className="loading-overlay">
          <div className="spinner" />
          <p>Generating summary…</p>
        </div>
      )}

      {summary && <SummaryCard summary={summary} />}

      <div className="chat-area">
        {pdfReady && !uploading ? (
          <>
            <ChatMessages
              messages={messages}
              loading={chatLoading}
              messagesEndRef={messagesEndRef}
            />
            <ChatInput onSend={handleSend} disabled={chatLoading || !fileInfo} />
          </>
        ) : !uploading && !fileInfo ? (
          <div className="empty-state">
            <div className="icon">💬</div>
            <h3>No PDF uploaded</h3>
            <p>Upload a PDF above to start chatting with your document.</p>
          </div>
        ) : null}
      </div>
    </div>
  );
}
