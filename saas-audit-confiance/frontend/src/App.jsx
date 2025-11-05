import React, {useState} from 'react'
export default function App(){
  const [domain, setDomain] = useState('')
  const [result, setResult] = useState(null)
  const token = localStorage.getItem('jwt')
  async function submit(e){
    e.preventDefault()
    const res = await fetch('http://localhost:8000/api/scan', {
      method: 'POST',
      headers: {'Content-Type':'application/json', 'Authorization': 'Bearer ' + token},
      body: JSON.stringify({domain})
    })
    const data = await res.json()
    setResult(data)
  }
  return (<div style={{padding:20}}><h1>Audit Confiance - MVP</h1>
    <a href="/login">Login</a>
    <form onSubmit={submit}>
      <input placeholder="example.com" value={domain} onChange={e=>setDomain(e.target.value)}/>
      <button type="submit">Scan</button>
    </form>
    {result && <div><h2>Result for {result.domain}</h2><p>Score: {result.score}</p><pre>{JSON.stringify(result.scans,null,2)}</pre></div>}
  </div>)
}
