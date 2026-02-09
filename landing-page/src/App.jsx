import React from 'react'
import './Landing.css'
import Header from './components/Header'
import Hero from './components/Hero'
import PlatformSelection from './components/PlatformSelection'
import BentoGrid from './components/BentoGrid'
import Privacy from './components/Privacy'
import Footer from './components/Footer'

function App() {
  return (
    <div className="landing-app">
      <div className="noise-overlay"></div>
      <div className="ambient-glow glow-1"></div>
      <div className="ambient-glow glow-2"></div>

      <Header />

      <main>
        <Hero />
        <PlatformSelection />
        <BentoGrid />
        <Privacy />
      </main>

      <Footer />
    </div>
  )
}

export default App
