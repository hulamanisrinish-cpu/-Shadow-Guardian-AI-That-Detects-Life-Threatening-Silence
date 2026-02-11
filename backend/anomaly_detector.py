from sklearn.ensemble import IsolationForest
import numpy as np
import pickle
import os

class IsolationForestDetector:
    """Fallback anomaly detector using Isolation Forest"""
    
    def __init__(self, model_path: str = "models/isolation_forest.pkl", contamination: float = 0.1):
        self.model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        self.model_path = model_path
        self.is_trained = False
        self.scaler_mean = None
        self.scaler_std = None
        
    def train(self, X: np.ndarray):
        """Train Isolation Forest on normal data"""
        # Normalize
        self.scaler_mean = X.mean(axis=0)
        self.scaler_std = X.std(axis=0) + 1e-8
        X_norm = (X - self.scaler_mean) / self.scaler_std
        
        # Train
        self.model.fit(X_norm)
        self.is_trained = True
        
        # Save
        self.save_model()
        
    def predict(self, features: np.ndarray) -> tuple:
        """
        Predict if features are anomalous
        Returns: (anomaly_score, is_anomaly)
        """
        if not self.is_trained:
            self.load_model()
        
        # Normalize
        if self.scaler_mean is not None:
            features_norm = (features - self.scaler_mean) / self.scaler_std
        else:
            features_norm = features
        
        # Reshape if needed
        if len(features_norm.shape) == 1:
            features_norm = features_norm.reshape(1, -1)
        
        # Predict
        prediction = self.model.predict(features_norm)[0]
        score = self.model.score_samples(features_norm)[0]
        
        # Convert to anomaly score (higher = more anomalous)
        anomaly_score = -score
        is_anomaly = prediction == -1
        
        return float(anomaly_score), bool(is_anomaly)
    
    def save_model(self):
        """Save model to disk"""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'scaler_mean': self.scaler_mean,
                'scaler_std': self.scaler_std,
                'is_trained': self.is_trained
            }, f)
        print(f"Isolation Forest model saved to {self.model_path}")
    
    def load_model(self):
        """Load model from disk"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
                self.model = data['model']
                self.scaler_mean = data['scaler_mean']
                self.scaler_std = data['scaler_std']
                self.is_trained = data['is_trained']
            print(f"Isolation Forest model loaded from {self.model_path}")
        else:
            print(f"No model found at {self.model_path}")
