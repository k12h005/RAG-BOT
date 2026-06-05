import { useRef, useState } from 'react';

export default function UploadZone({ onUpload, uploading }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);

  const handleFile = (file) => {
    if (file && file.type === 'application/pdf') {
      onUpload(file);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    handleFile(file);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    setDragging(true);
  };

  const handleDragLeave = () => setDragging(false);

  return (
    <div className="upload-section">
      <div
        className={`upload-zone ${dragging ? 'dragging' : ''}`}
        onClick={() => !uploading && inputRef.current?.click()}
        onDrop={handleDrop}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
      >
        <span className="upload-icon">📎</span>
        <div className="upload-text">
          <h3>{uploading ? 'Processing…' : 'Upload a PDF'}</h3>
          <p>Click or drag & drop your PDF file here</p>
        </div>
        <input
          ref={inputRef}
          type="file"
          accept=".pdf"
          className="upload-input"
          onChange={(e) => handleFile(e.target.files[0])}
          disabled={uploading}
        />
      </div>
    </div>
  );
}
