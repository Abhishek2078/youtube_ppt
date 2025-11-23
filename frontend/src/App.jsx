import { useState } from 'react'
import { processVideo } from './api'
import './App.css'

function App() {
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState('')
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!url) return

    setLoading(true)
    setError(null)
    setResult(null)
    setStatus('Processing video... This may take a while.')

    try {
      const data = await processVideo(url)
      setResult(data)
      setStatus('Processing complete!')
    } catch (err) {
      setError(err.error || 'An error occurred')
      setStatus('')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>YouTube to PDF/PPT</h1>
      <p>Enter a YouTube URL to extract frames and convert them to PDF or PPT.</p>

      <form onSubmit={handleSubmit} className="input-group">
        <input
          type="text"
          placeholder="https://www.youtube.com/watch?v=..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          disabled={loading}
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Processing...' : 'Process'}
        </button>
      </form>

      {status && <div className="status">{status}</div>}

      {error && <div className="error">Error: {error}</div>}

      {result && (
        <div className="results">
          <a href={`http://localhost:5001${result.pdf_url}`} className="download-btn" target="_blank" rel="noreferrer">
            Download PDF
          </a>
          <a href={`http://localhost:5001${result.ppt_url}`} className="download-btn" target="_blank" rel="noreferrer">
            Download PPT
          </a>
        </div>
      )}
    </div>
  )
}

export default App
