
import { useState } from 'react'
import './App.css'

function App() {
  const [text, setText] = useState('')
  const [loading, setLoading] = useState(false)
  const [audioUrl, setAudioUrl] = useState('')
  const [error, setError] = useState('')

  const maxLength = 1000

  
     const handleGenerate = async () => {
    if (!text.trim()) {
        setError('Please enter some Khmer text first.')
        return
    }

    setLoading(true)
    setError('')
    setAudioUrl('')

    try {
        const response = await fetch('http://localhost:8000/tts', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
        })

        if (!response.ok) {
        const result = await response.json()
        throw new Error(result.detail || 'Speech generation failed.')
        }

        const audioBlob = await response.blob()
        const audioUrl = URL.createObjectURL(audioBlob)
        setAudioUrl(audioUrl)

    } catch (err) {
        setError(err.message)
    } finally {
        setLoading(false)
    }
    }


  return (
    <div className="app">
      <header className="navbar">
        <a className="brand" href="/">
          <span className="brand-icon">K</span>
          <span>KhmerVoice<span className="brand-ai"> AI</span></span>
        </a>
        <span className="nav-label">KHMER TEXT TO SPEECH</span>
      </header>

      <main>
        <section className="hero">
          <span className="eyebrow">✦ AI-POWERED KHMER SPEECH</span>
          <h1>
            Give your words
            <br />
            <span>a voice.</span>
          </h1>
          <p>
            Transform Khmer text into natural-sounding speech
            with the power of AI.
          </p>
        </section>

        <section className="workspace">
          <div className="workspace-heading">
            <div>
              <span className="step-label">01 — YOUR CONTENT</span>
              <h2>Enter your text</h2>
            </div>
            <span className="language-tag">ភាសាខ្មែរ · Khmer</span>
          </div>

          <textarea
            value={text}
            onChange={(e) => setText(e.target.value.slice(0, maxLength))}
            placeholder="សូមបញ្ចូលអត្ថបទភាសាខ្មែររបស់អ្នកនៅទីនេះ..."
            maxLength={maxLength}
          />

          <div className="input-footer">
            <span>Write or paste your Khmer text above</span>
            <span>{text.length} / {maxLength}</span>
          </div>

          <button
            className="generate-button"
            onClick={handleGenerate}
            disabled={loading || !text.trim()}
          >
            {loading ? 'Generating speech...' : 'Generate Speech  →'}
          </button>

          {error && <p className="error-message">{error}</p>}

          {audioUrl && (
            <div className="audio-result">
              <span className="step-label">02 — YOUR AUDIO</span>
              <h2>Your speech is ready!</h2>
              <audio controls src={audioUrl} />
              <a href={audioUrl} download="khmer-voice.wav">
                Download audio ↓
              </a>
            </div>
          )}
        </section>

        <section className="features">
          <div>
            <span>01</span>
            <h3>Khmer Language</h3>
            <p>Designed for Khmer text and speech.</p>
          </div>
          <div>
            <span>02</span>
            <h3>AI Powered</h3>
            <p>Powered by the Spark-TTS model.</p>
          </div>
          <div>
            <span>03</span>
            <h3>Simple to Use</h3>
            <p>Enter text and generate audio.</p>
          </div>
        </section>
      </main>

      <footer>
        <span>KhmerVoice AI</span>
        <span>Built with Spark-TTS 0.5B</span>
      </footer>
    </div>
  )
}

export default App
