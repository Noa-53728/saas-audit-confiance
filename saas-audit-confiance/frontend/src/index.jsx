import React from 'react'
import { createRoot } from 'react-dom/client'
import App from './App'
import Login from './Login'
import MagicCallback from './MagicCallback'
import { BrowserRouter, Routes, Route } from 'react-router-dom'

createRoot(document.getElementById('root')).render(
  <BrowserRouter>
    <Routes>
      <Route path='/' element={<App/>}/>
      <Route path='/login' element={<Login/>}/>
      <Route path='/magic-callback' element={<MagicCallback/>}/>
    </Routes>
  </BrowserRouter>
)
