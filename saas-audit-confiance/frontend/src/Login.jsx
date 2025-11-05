import React, {useState} from 'react'
export default function Login(){
  const [email, setEmail] = useState('')
  const [msg, setMsg] = useState(null)
  async function send(e){
    e.preventDefault()
    const res = await fetch('http://localhost:8000/api/auth/magic-link', {
      method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({email})
    })
    const data = await res.json()
    setMsg('Magic link sent (in dev you get token in response). Token: ' + (data.magic_token || 'sent'))
  }
  return (<div style={{padding:20}}><h1>Login</h1><form onSubmit={send}><input value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@example.com"/><button>Send</button></form>{msg && <p>{msg}</p>}</div>)
}
