import librosa
import numpy as np
import sounddevice as sd
import soundfile as sf
from typing import Dict, List
import io

class AudioProcessor:
    def __init__(self, sample_rate: int = 22050, duration: float = 3.0):
        self.sample_rate = sample_rate
        self.duration = duration
        self.n_samples = int(sample_rate * duration)
        
    def extract_features(self, audio_data: np.ndarray) -> Dict[str, any]:
        """Extract acoustic features from audio data"""
        
        # Ensure audio is 1D
        if len(audio_data.shape) > 1:
            audio_data = np.mean(audio_data, axis=1)
        
        # RMS Energy
        rms = float(np.sqrt(np.mean(audio_data**2)))
        
        # Zero Crossing Rate
        zcr = float(np.mean(librosa.feature.zero_crossing_rate(audio_data)))
        
        # Spectral Centroid
        spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=self.sample_rate)
        spectral_centroid = float(np.mean(spectral_centroids))
        
        # MFCC (Mel-frequency cepstral coefficients)
        mfccs = librosa.feature.mfcc(y=audio_data, sr=self.sample_rate, n_mfcc=13)
        mfcc_mean = mfccs.mean(axis=1).tolist()
        
        # Spectral Rolloff
        spectral_rolloff = librosa.feature.spectral_rolloff(y=audio_data, sr=self.sample_rate)
        rolloff = float(np.mean(spectral_rolloff))
        
        # Spectral Bandwidth
        spectral_bandwidth = librosa.feature.spectral_bandwidth(y=audio_data, sr=self.sample_rate)
        bandwidth = float(np.mean(spectral_bandwidth))
        
        return {
            "rms_energy": rms,
            "zero_crossing_rate": zcr,
            "spectral_centroid": spectral_centroid,
            "spectral_rolloff": rolloff,
            "spectral_bandwidth": bandwidth,
            "mfcc_mean": mfcc_mean
        }
    
    def record_audio(self) -> np.ndarray:
        """Record audio from microphone"""
        print(f"Recording {self.duration} seconds of audio...")
        audio_data = sd.rec(int(self.duration * self.sample_rate), 
                           samplerate=self.sample_rate, 
                           channels=1, 
                           dtype='float32')
        sd.wait()
        return audio_data.flatten()
    
    def load_audio_file(self, file_path: str) -> np.ndarray:
        """Load audio from file"""
        audio_data, sr = librosa.load(file_path, sr=self.sample_rate, duration=self.duration)
        return audio_data
    
    def process_audio_bytes(self, audio_bytes: bytes) -> Dict[str, any]:
        """Process audio from bytes (for API uploads)"""
        audio_data, sr = sf.read(io.BytesIO(audio_bytes))
        
        # Resample if necessary
        if sr != self.sample_rate:
            audio_data = librosa.resample(audio_data, orig_sr=sr, target_sr=self.sample_rate)
        
        # Trim or pad to desired duration
        target_length = self.n_samples
        if len(audio_data) > target_length:
            audio_data = audio_data[:target_length]
        elif len(audio_data) < target_length:
            audio_data = np.pad(audio_data, (0, target_length - len(audio_data)))
        
        return self.extract_features(audio_data)
    
    def create_feature_vector(self, features: Dict[str, any]) -> np.ndarray:
        """Convert features dict to numpy array for ML model"""
        feature_list = [
            features["rms_energy"],
            features["zero_crossing_rate"],
            features["spectral_centroid"],
            features["spectral_rolloff"],
            features["spectral_bandwidth"]
        ]
        feature_list.extend(features["mfcc_mean"])
        return np.array(feature_list, dtype=np.float32)
