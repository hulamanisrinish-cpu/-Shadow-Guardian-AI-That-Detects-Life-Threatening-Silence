import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Shield } from 'lucide-react'

const Navbar = () => {
  const navigate = useNavigate()

  return (
    <nav className="px-8 py-6 border-b border-gray-800 flex justify-between items-center">
      <div 
        className="flex items-center space-x-2 cursor-pointer"
        onClick={() => navigate('/')}
      >
        <Shield className="w-8 h-8 text-cyber-purple" />
        <span className="text-2xl font-bold gradient-text">Shadow Guardian</span>
      </div>
      <div className="flex space-x-4">
        <button 
          onClick={() => navigate('/')} 
          className="px-4 py-2 hover:text-cyber-purple transition"
        >
          Home
        </button>
        <button 
          onClick={() => navigate('/dashboard')} 
          className="px-4 py-2 hover:text-cyber-purple transition"
        >
          Dashboard
        </button>
        <button 
          onClick={() => navigate('/alerts')} 
          className="px-4 py-2 hover:text-cyber-purple transition"
        >
          Alerts
        </button>
        <button 
          onClick={() => navigate('/about')} 
          className="px-4 py-2 hover:text-cyber-purple transition"
        >
          About
        </button>
      </div>
    </nav>
  )
}

export default Navbar
