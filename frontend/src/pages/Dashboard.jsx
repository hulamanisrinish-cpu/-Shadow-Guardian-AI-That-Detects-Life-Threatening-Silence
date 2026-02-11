import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'
import { Shield, Activity, AlertTriangle, Upload, Home } from 'lucide-react'
import axios from 'axios'

const Dashboard = () => {
  const navigate = useNavigate()
  const [stats, setStats] = useState({ total_audio_logs: 0, total_anomalies: 0, unresolved_anomalies: 0 })
  const [audioLogs, setAudioLogs] = useState([])
  const [anomalies, setAnomalies] = useState([])
  const [isAnalyzing, setIsAnalyzing] = useState(false)
  const [latestResult, setLatestResult] = useState(null)

  useEffect(() => {
    fetchData()
    const interval = setInterval(fetchData, 5000)
    return () => clearInterval(interval)
  }, [])

  const fetchData = async () => {
    try {
      const [statsRes, logsRes, anomaliesRes] = await Promise.all([
        axios.get('/api/stats'),
        axios.get('/api/audio-logs?limit=20'),
        axios.get('/api/anomalies?limit=10')
      ])
      setStats(statsRes.data)
      setAudioLogs(logsRes.data)
      setAnomalies(anomaliesRes.data)
    } catch (error) {
      console.error('Error fetching data:', error)
    }
  }

  const handleFileUpload = async (event) => {
    const file = event.target.files[0]
    if (!file) return

    setIsAnalyzing(true)
    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await axios.post('/api/analyze', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      setLatestResult(response.data)
      fetchData()
    } catch (error) {
      console.error('Error analyzing audio:', error)
      alert('Error analyzing audio. Please try again.')
    } finally {
      setIsAnalyzing(false)
    }
  }

  const chartData = audioLogs.slice().reverse().map((log, idx) => ({
    time: idx,
    score: log.anomaly_score || 0,
    energy: log.rms_energy || 0
  }))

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
          <button onClick={() => navigate('/alerts')} className="px-4 py-2 glass-card rounded-lg hover:bg-cyber-dark transition">
            Alerts
          </button>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-8 py-8">
        {/* Stats Cards */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <div className="glass-card p-6 rounded-xl">
            <div className="flex items-center justify-between mb-2">
              <span className="text-gray-400">Total Logs</span>
              <Activity className="w-5 h-5 text-blue-500" />
            </div>
            <div className="text-3xl font-bold">{stats.total_audio_logs}</div>
          </div>

          <div className="glass-card p-6 rounded-xl">
            <div className="flex items-center justify-between mb-2">
              <span className="text-gray-400">Total Anomalies</span>
              <AlertTriangle className="w-5 h-5 text-yellow-500" />
            </div>
            <div className="text-3xl font-bold">{stats.total_anomalies}</div>
          </div>

          <div className="glass-card p-6 rounded-xl">
            <div className="flex items-center justify-between mb-2">
              <span className="text-gray-400">Unresolved</span>
              <AlertTriangle className="w-5 h-5 text-red-500" />
            </div>
            <div className="text-3xl font-bold text-red-500">{stats.unresolved_anomalies}</div>
          </div>

          <div className="glass-card p-6 rounded-xl">
            <div className="flex items-center justify-between mb-2">
              <span className="text-gray-400">System Status</span>
              <div className="w-3 h-3 bg-green-500 rounded-full animate-pulse"></div>
            </div>
            <div className="text-xl font-bold text-green-500">Operational</div>
          </div>
        </div>

        {/* Upload Section */}
        <div className="glass-card p-8 rounded-xl mb-8">
          <h2 className="text-2xl font-bold mb-4">Analyze Audio</h2>
          <div className="flex items-center space-x-4">
            <label className="flex-1">
              <input
                type="file"
                accept="audio/*"
                onChange={handleFileUpload}
                className="hidden"
                disabled={isAnalyzing}
              />
              <div className="px-6 py-4 bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 rounded-lg cursor-pointer text-center font-semibold flex items-center justify-center space-x-2 transition glow-purple">
                <Upload className="w-5 h-5" />
                <span>{isAnalyzing ? 'Analyzing...' : 'Upload Audio File'}</span>
              </div>
            </label>
          </div>

          {latestResult && (
            <div className={`mt-6 p-6 rounded-lg ${latestResult.is_anomaly ? 'bg-red-500/20 border border-red-500/50' : 'bg-green-500/20 border border-green-500/50'}`}>
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-xl font-bold">Analysis Result</h3>
                <span className={`px-4 py-2 rounded-full font-semibold ${latestResult.is_anomaly ? 'bg-red-500' : 'bg-green-500'}`}>
                  {latestResult.is_anomaly ? 'ANOMALY DETECTED' : 'NORMAL'}
                </span>
              </div>
              <div className="grid md:grid-cols-3 gap-4 text-sm">
                <div>
                  <span className="text-gray-400">Anomaly Score:</span>
                  <div className="text-2xl font-bold">{latestResult.anomaly_score.toFixed(4)}</div>
                </div>
                <div>
                  <span className="text-gray-400">RMS Energy:</span>
                  <div className="text-2xl font-bold">{latestResult.features.rms_energy.toFixed(4)}</div>
                </div>
                <div>
                  <span className="text-gray-400">Spectral Centroid:</span>
                  <div className="text-2xl font-bold">{latestResult.features.spectral_centroid.toFixed(0)}</div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Charts */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          <div className="glass-card p-6 rounded-xl">
            <h3 className="text-xl font-bold mb-4">Anomaly Score Timeline</h3>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#333" />
                <XAxis dataKey="time" stroke="#666" />
                <YAxis stroke="#666" />
                <Tooltip contentStyle={{ backgroundColor: '#1a1a2e', border: '1px solid #8b5cf6' }} />
                <Line type="monotone" dataKey="score" stroke="#8b5cf6" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>

          <div className="glass-card p-6 rounded-xl">
            <h3 className="text-xl font-bold mb-4">Audio Energy Levels</h3>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#333" />
                <XAxis dataKey="time" stroke="#666" />
                <YAxis stroke="#666" />
                <Tooltip contentStyle={{ backgroundColor: '#1a1a2e', border: '1px solid #3b82f6' }} />
                <Line type="monotone" dataKey="energy" stroke="#3b82f6" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Recent Anomalies */}
        <div className="glass-card p-6 rounded-xl">
          <h3 className="text-xl font-bold mb-4">Recent Anomalies</h3>
          <div className="space-y-3">
            {anomalies.length === 0 ? (
              <p className="text-gray-400 text-center py-8">No anomalies detected yet</p>
            ) : (
              anomalies.map((anomaly) => (
                <div key={anomaly.id} className="p-4 bg-cyber-dark rounded-lg border border-red-500/30 hover:border-red-500/50 transition">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
                          anomaly.severity === 'HIGH' ? 'bg-red-500' : 'bg-yellow-500'
                        }`}>
                          {anomaly.severity}
                        </span>
                        <span className="text-sm text-gray-400">{new Date(anomaly.timestamp).toLocaleString()}</span>
                      </div>
                      <p className="text-gray-300">{anomaly.description}</p>
                    </div>
                    <div className="text-right">
                      <div className="text-2xl font-bold text-red-500">{anomaly.anomaly_score.toFixed(4)}</div>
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

export default Dashboard
