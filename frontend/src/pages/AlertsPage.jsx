import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Shield, Home, Bell, CheckCircle, XCircle } from 'lucide-react'
import axios from 'axios'

const AlertsPage = () => {
  const navigate = useNavigate()
  const [anomalies, setAnomalies] = useState([])

  useEffect(() => {
    fetchAnomalies()
    const interval = setInterval(fetchAnomalies, 5000)
    return () => clearInterval(interval)
  }, [])

  const fetchAnomalies = async () => {
    try {
      const response = await axios.get('/api/anomalies?limit=50')
      setAnomalies(response.data)
    } catch (error) {
      console.error('Error fetching anomalies:', error)
    }
  }

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'HIGH': return 'bg-red-500'
      case 'MEDIUM': return 'bg-yellow-500'
      case 'LOW': return 'bg-blue-500'
      default: return 'bg-gray-500'
    }
  }

  return (
    <div className="min-h-screen bg-cyber-darker">
      {/* Header */}
      <nav className="px-8 py-6 border-b border-gray-800 flex justify-between items-center">
        <div className="flex items-center space-x-2">
          <Shield className="w-8 h-8 text-cyber-purple" />
          <span className="text-2xl font-bold gradient-text">Shadow Guardian</span>
        </div>
        <div className="flex space-x-4">
          <button onClick={() => navigate('/')} className="px-4 py-2 glass-card rounded-lg hover:bg-cyber-dark transition flex items-center space-x-2">
            <Home className="w-4 h-4" />
            <span>Home</span>
          </button>
          <button onClick={() => navigate('/dashboard')} className="px-4 py-2 glass-card rounded-lg hover:bg-cyber-dark transition">
            Dashboard
          </button>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-8 py-8">
        <div className="flex items-center space-x-3 mb-8">
          <Bell className="w-8 h-8 text-cyber-purple" />
          <h1 className="text-4xl font-bold">Alert History</h1>
        </div>

        {/* Summary Cards */}
        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <div className="glass-card p-6 rounded-xl">
            <div className="text-gray-400 mb-2">Total Alerts</div>
            <div className="text-3xl font-bold">{anomalies.length}</div>
          </div>
          <div className="glass-card p-6 rounded-xl">
            <div className="text-gray-400 mb-2">Unresolved</div>
            <div className="text-3xl font-bold text-red-500">
              {anomalies.filter(a => !a.resolved).length}
            </div>
          </div>
          <div className="glass-card p-6 rounded-xl">
            <div className="text-gray-400 mb-2">Resolved</div>
            <div className="text-3xl font-bold text-green-500">
              {anomalies.filter(a => a.resolved).length}
            </div>
          </div>
        </div>

        {/* Alerts List */}
        <div className="glass-card p-6 rounded-xl">
          <h2 className="text-2xl font-bold mb-6">All Alerts</h2>
          <div className="space-y-4">
            {anomalies.length === 0 ? (
              <div className="text-center py-12 text-gray-400">
                <Bell className="w-16 h-16 mx-auto mb-4 opacity-50" />
                <p>No alerts yet. System is monitoring...</p>
              </div>
            ) : (
              anomalies.map((anomaly) => (
                <div 
                  key={anomaly.id} 
                  className={`p-6 rounded-lg border transition hover:scale-[1.02] ${
                    anomaly.resolved 
                      ? 'bg-cyber-dark border-gray-700' 
                      : 'bg-red-500/10 border-red-500/50 glow-red'
                  }`}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-3">
                        <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getSeverityColor(anomaly.severity)}`}>
                          {anomaly.severity}
                        </span>
                        <span className="text-sm text-gray-400">
                          {new Date(anomaly.timestamp).toLocaleString()}
                        </span>
                        {anomaly.resolved ? (
                          <div className="flex items-center space-x-1 text-green-500 text-sm">
                            <CheckCircle className="w-4 h-4" />
                            <span>Resolved</span>
                          </div>
                        ) : (
                          <div className="flex items-center space-x-1 text-red-500 text-sm">
                            <XCircle className="w-4 h-4" />
                            <span>Active</span>
                          </div>
                        )}
                      </div>
                      <p className="text-lg mb-2">{anomaly.description}</p>
                      <div className="flex items-center space-x-6 text-sm text-gray-400">
                        <div>
                          <span className="font-semibold">Anomaly Score:</span> {anomaly.anomaly_score.toFixed(4)}
                        </div>
                        <div>
                          <span className="font-semibold">ID:</span> #{anomaly.id}
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-3xl font-bold text-red-500 mb-1">
                        {anomaly.anomaly_score.toFixed(3)}
                      </div>
                      <div className="text-xs text-gray-400">Score</div>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default AlertsPage
