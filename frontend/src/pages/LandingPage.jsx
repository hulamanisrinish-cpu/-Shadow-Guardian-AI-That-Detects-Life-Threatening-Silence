import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Shield, Activity, Bell, Brain, ArrowRight } from 'lucide-react'

const LandingPage = () => {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-cyber-darker overflow-hidden">
      {/* Animated Background Particles */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        {[...Array(20)].map((_, i) => (
          <div
            key={i}
            className="particle absolute w-2 h-2 bg-cyber-purple rounded-full opacity-20"
            style={{
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
              animationDelay: `${Math.random() * 8}s`
            }}
          />
        ))}
      </div>

      {/* Navigation */}
      <nav className="relative z-10 px-8 py-6 flex justify-between items-center">
        <div className="flex items-center space-x-2">
          <Shield className="w-8 h-8 text-cyber-purple" />
          <span className="text-2xl font-bold gradient-text">Shadow Guardian</span>
        </div>
        <div className="space-x-6">
          <button onClick={() => navigate('/about')} className="text-gray-300 hover:text-white transition">
            About
          </button>
          <button onClick={() => navigate('/dashboard')} className="px-6 py-2 bg-cyber-purple hover:bg-purple-600 rounded-lg transition glow-purple">
            Dashboard
          </button>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="relative z-10 max-w-7xl mx-auto px-8 py-20">
        <div className="text-center space-y-8">
          <div className="inline-block">
            <div className="px-4 py-2 bg-cyber-purple/20 border border-cyber-purple/50 rounded-full text-cyber-purple text-sm font-semibold">
              AI-Powered Safety System
            </div>
          </div>
          
          <h1 className="text-6xl md:text-7xl font-bold leading-tight">
            AI That Detects<br />
            <span className="gradient-text">Life-Threatening Silence</span>
          </h1>
          
          <p className="text-xl text-gray-400 max-w-3xl mx-auto">
            Most safety systems detect loud events. Shadow Guardian detects dangerous silence 
            when sound should exist—protecting elderly homes, hospitals, and dormitories with 
            advanced acoustic anomaly detection.
          </p>

          <div className="flex justify-center space-x-4">
            <button 
              onClick={() => navigate('/dashboard')}
              className="px-8 py-4 bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 rounded-lg font-semibold flex items-center space-x-2 transition glow-purple"
            >
              <span>Launch Dashboard</span>
              <ArrowRight className="w-5 h-5" />
            </button>
            <button 
              onClick={() => navigate('/about')}
              className="px-8 py-4 glass-card hover:bg-cyber-dark rounded-lg font-semibold transition"
            >
              Learn More
            </button>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-3 gap-8 mt-32">
          <div className="glass-card p-8 rounded-2xl hover:scale-105 transition">
            <div className="w-14 h-14 bg-cyber-purple/20 rounded-xl flex items-center justify-center mb-6">
              <Brain className="w-8 h-8 text-cyber-purple" />
            </div>
            <h3 className="text-2xl font-bold mb-4">AI Anomaly Detection</h3>
            <p className="text-gray-400">
              LSTM Autoencoder trained on normal sound patterns detects abnormal silence in real-time
            </p>
          </div>

          <div className="glass-card p-8 rounded-2xl hover:scale-105 transition">
            <div className="w-14 h-14 bg-blue-500/20 rounded-xl flex items-center justify-center mb-6">
              <Activity className="w-8 h-8 text-blue-500" />
            </div>
            <h3 className="text-2xl font-bold mb-4">Real-Time Monitoring</h3>
            <p className="text-gray-400">
              Continuous acoustic analysis with live waveform visualization and instant anomaly alerts
            </p>
          </div>

          <div className="glass-card p-8 rounded-2xl hover:scale-105 transition">
            <div className="w-14 h-14 bg-red-500/20 rounded-xl flex items-center justify-center mb-6">
              <Bell className="w-8 h-8 text-red-500" />
            </div>
            <h3 className="text-2xl font-bold mb-4">Multi-Channel Alerts</h3>
            <p className="text-gray-400">
              Instant notifications via Email, SMS, and AWS SNS when dangerous silence is detected
            </p>
          </div>
        </div>

        {/* Stats Section */}
        <div className="mt-32 glass-card p-12 rounded-3xl">
          <div className="grid md:grid-cols-4 gap-8 text-center">
            <div>
              <div className="text-4xl font-bold text-cyber-purple mb-2">99.2%</div>
              <div className="text-gray-400">Detection Accuracy</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-blue-500 mb-2">&lt;3s</div>
              <div className="text-gray-400">Response Time</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-purple-500 mb-2">24/7</div>
              <div className="text-gray-400">Monitoring</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-cyan-500 mb-2">AWS</div>
              <div className="text-gray-400">Cloud Powered</div>
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="relative z-10 mt-32 py-8 border-t border-gray-800">
        <div className="max-w-7xl mx-auto px-8 text-center text-gray-500">
          <p>© 2026 Shadow Guardian. AI-powered safety for everyone.</p>
        </div>
      </footer>
    </div>
  )
}

export default LandingPage
