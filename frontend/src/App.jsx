import { useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export default function App() {
  const [query, setQuery] = useState('LLM alignment 2024')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [data, setData] = useState(null)

  async function runSearch() {
    setLoading(true); setError(''); setData(null)
    try {
      const res = await fetch(`${API_BASE}/api/summarize`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query, max_results: 5 })
      })
      if (!res.ok) throw new Error(await res.text())
      const json = await res.json()
      setData(json)
    } catch (e) {
      setError(typeof e === 'string' ? e : e.message || 'Failed')
    } finally {
      setLoading(false)
    }
  }

  function copyMarkdown() {
    if (!data) return
    const md = `# Summary\n\n${data.summary}\n\n## Sources\n` + data.papers.map((p, i) =>
      `- [${i+1}] **${p.title}** — ${p.authors.slice(0,3).join(', ')} ([link](${p.link}))`
    ).join('\n')
    navigator.clipboard.writeText(md)
  }

  return (
    <div className="container">
      <h1>AI Research Summarizer</h1>
      <div className="small">Enter a topic, fetch recent arXiv papers, and get a concise summary with citations.</div>
      <div className="inputRow">
        <input value={query} onChange={e=>setQuery(e.target.value)} placeholder="e.g., diffusion models text-to-image 2024" />
        <button onClick={runSearch} disabled={loading}>{loading ? 'Summarizing…' : 'Summarize'}</button>
      </div>

      {error && <div className="card" style={{border:'1px solid #ef4444', color:'#fecaca'}}>{String(error)}</div>}
      {data && (
        <div className="card">
          <h3>Summary</h3>
          <div style={{whiteSpace:'pre-wrap'}}>{data.summary}</div>
          <div className="papers">
            <h3>Sources</h3>
            {data.papers.map((p, i) => (
              <div key={p.link + i} className="paper">
                <div className="badge">[{i+1}]</div>
                <a className="link" href={p.link} target="_blank" rel="noreferrer">{p.title}</a>
                <div className="small">{p.authors.slice(0,3).join(', ')}</div>
              </div>
            ))}
          </div>
          <div style={{marginTop:12, display:'flex', gap:8}}>
            <button onClick={copyMarkdown}>Copy as Markdown</button>
          </div>
        </div>
      )}
    </div>
  )
}
