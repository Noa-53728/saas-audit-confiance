import React, {useEffect} from 'react'
import { useSearchParams, useNavigate } from 'react-router-dom'

export default function MagicCallback(){
  const [searchParams] = useSearchParams()
  const token = searchParams.get('token')
  const navigate = useNavigate()
  useEffect(()=>{
    if(token){
      // verify token at backend to receive jwt
      fetch('http://localhost:8000/api/auth/verify?token=' + token).then(r=>r.json()).then(data=>{
        if(data.access_token){
          localStorage.setItem('jwt', data.access_token)
          navigate('/')
        }else{
          console.error('No access token', data)
        }
      })
    }
  },[token])
  return <div>Processing magic link...</div>
}
