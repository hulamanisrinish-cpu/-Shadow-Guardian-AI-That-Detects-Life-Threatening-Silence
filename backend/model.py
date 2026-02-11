import torch
import torch.nn as nn
import numpy as np
from typing import Tuple
import os

class LSTMAutoencoder(nn.Module):
    def __init__(self, input_dim: int = 18, hidden_dim: int = 32, latent_dim: int = 8, num_layers: int = 2):
        super(LSTMAutoencoder, self).__init__()
        
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.latent_dim = latent_dim
        self.num_layers = num_layers
        
        # Encoder
        self.encoder_lstm = nn.LSTM(
            input_size=input_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.2 if num_layers > 1 else 0
        )
        self.encoder_fc = nn.Linear(hidden_dim, latent_dim)
        
        # Decoder
        self.decoder_fc = nn.Linear(latent_dim, hidden_dim)
        self.decoder_lstm = nn.LSTM(
            input_size=hidden_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.2 if num_layers > 1 else 0
        )
        self.output_fc = nn.Linear(hidden_dim, input_dim)
        
    def encode(self, x):
        # x shape: (batch, seq_len, input_dim)
        lstm_out, (hidden, cell) = self.encoder_lstm(x)
        # Use last hidden state
        encoded = self.encoder_fc(lstm_out[:, -1, :])
        return encoded
    
    def decode(self, z, seq_len):
        # z shape: (batch, latent_dim)
        decoded = self.decoder_fc(z)
        # Repeat for sequence length
        decoded = decoded.unsqueeze(1).repeat(1, seq_len, 1)
        lstm_out, _ = self.decoder_lstm(decoded)
        output = self.output_fc(lstm_out)
        return output
    
    def forward(self, x):
        seq_len = x.size(1)
        encoded = self.encode(x)
        decoded = self.decode(encoded, seq_len)
        return decoded

class AnomalyDetectorModel:
    def __init__(self, model_path: str = "models/autoencoder.pt", threshold: float = 0.05):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = None
        self.threshold = threshold
        self.model_path = model_path
        self.scaler_mean = None
        self.scaler_std = None
        
    def load_model(self):
        """Load trained model from disk"""
        if os.path.exists(self.model_path):
            checkpoint = torch.load(self.model_path, map_location=self.device)
            self.model = LSTMAutoencoder(
                input_dim=checkpoint.get('input_dim', 18),
                hidden_dim=checkpoint.get('hidden_dim', 32),
                latent_dim=checkpoint.get('latent_dim', 8),
                num_layers=checkpoint.get('num_layers', 2)
            )
            self.model.load_state_dict(checkpoint['model_state_dict'])
            self.model.to(self.device)
            self.model.eval()
            self.threshold = checkpoint.get('threshold', 0.05)
            self.scaler_mean = checkpoint.get('scaler_mean')
            self.scaler_std = checkpoint.get('scaler_std')
            print(f"Model loaded from {self.model_path}")
        else:
            print(f"No model found at {self.model_path}, initializing new model")
            self.model = LSTMAutoencoder().to(self.device)
            
    def save_model(self, scaler_mean=None, scaler_std=None):
        """Save model to disk"""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        checkpoint = {
            'model_state_dict': self.model.state_dict(),
            'input_dim': self.model.input_dim,
            'hidden_dim': self.model.hidden_dim,
            'latent_dim': self.model.latent_dim,
            'num_layers': self.model.num_layers,
            'threshold': self.threshold,
            'scaler_mean': scaler_mean if scaler_mean is not None else self.scaler_mean,
            'scaler_std': scaler_std if scaler_std is not None else self.scaler_std
        }
        torch.save(checkpoint, self.model_path)
        print(f"Model saved to {self.model_path}")
    
    def normalize_features(self, features: np.ndarray) -> np.ndarray:
        """Normalize features using stored mean and std"""
        if self.scaler_mean is not None and self.scaler_std is not None:
            return (features - self.scaler_mean) / (self.scaler_std + 1e-8)
        return features
    
    def predict(self, features: np.ndarray) -> Tuple[float, bool]:
        """
        Predict anomaly score for given features
        Returns: (reconstruction_error, is_anomaly)
        """
        if self.model is None:
            self.load_model()
        
        # Normalize
        features_norm = self.normalize_features(features)
        
        # Convert to tensor and add batch and sequence dimensions
        x = torch.FloatTensor(features_norm).unsqueeze(0).unsqueeze(0).to(self.device)
        
        with torch.no_grad():
            reconstruction = self.model(x)
            mse = nn.functional.mse_loss(reconstruction, x, reduction='mean')
            reconstruction_error = mse.item()
        
        is_anomaly = reconstruction_error > self.threshold
        
        return reconstruction_error, is_anomaly
