import React, { useEffect } from 'react'
import { AlertTriangle, X } from 'lucide-react'

const AlertNotification = ({ alert, onClose }) => {
  useEffect(() => {
    const timer = setTimeout(() => {
      onClose()
    }, 10000) // Auto-close after 10 seconds

    return () => clearTimeout(timer)
  }, [onClose])

  const severityColors = {
    HIGH: 'bg-red-500/20 border-red-500',
    MEDIUM: 'bg-yellow-500/20 border-yellow-500',
    LOW: 'bg-blue-500/20 border-blue-500'
  }

  return (
    <div className={`fixed top-4 right-4 z-50 glass-card p-4 rounded-lg border-2 ${severityColors[alert.severity]} min-w-[300px] max-w-[400px] animate-slide-in`}>
      <div className="flex items-start justify-between">
        <div className="flex items-start space-x-3">
          <AlertTriangle className="w-6 h-6 text-red-500 flex-shrink-0 mt-1" />
          <div>
            <h4 className="font-bold text-lg mb-1">Anomaly Detected!</h4>
            <p className="text-sm text-gray-300 mb-2">{alert.description}</p>
            <div className="flex items-center space-x-4 text-xs text-gray-400">
              <span>Score: {alert.anomaly_score.toFixed(4)}</span>
              <span className={`px-2 py-1 rounded ${severityColors[alert.severity]}`}>
                {alert.severity}
              </span>
            </div>
          </div>
        </div>
        <button 
          onClick={onClose}
          className="text-gray-400 hover:text-white transition"
        >
          <X className="w-5 h-5" />
        </button>
      </div>
    </div>
  )
}

export default AlertNotification
