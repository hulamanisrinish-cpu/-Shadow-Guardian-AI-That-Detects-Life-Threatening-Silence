import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
from model import LSTMAutoencoder
from audio_processor import AudioProcessor
import os
import glob
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

def load_training_data(data_dir: str = "../demo_data/normal"):
    """Load normal audio samples for training"""
    processor = AudioProcessor()
    features_list = []
    
    audio_files = glob.glob(os.path.join(data_dir, "*.wav"))
    
    if not audio_files:
        print("No training data found. Generating synthetic normal data...")
        # Generate synthetic normal ambient sound features
        for i in range(100):
            # Simulate normal ambient sound characteristics
            features = {
                "rms_energy": np.random.uniform(0.01, 0.05),
                "zero_crossing_rate": np.random.uniform(0.05, 0.15),
                "spectral_centroid": np.random.uniform(1000, 3000),
                "spectral_rolloff": np.random.uniform(2000, 5000),
                "spectral_bandwidth": np.random.uniform(1000, 2500),
                "mfcc_mean": np.random.randn(13).tolist()
            }
            feature_vector = processor.create_feature_vector(features)
            features_list.append(feature_vector)
    else:
        print(f"Loading {len(audio_files)} audio files...")
        for audio_file in audio_files:
            try:
                audio_data = processor.load_audio_file(audio_file)
                features = processor.extract_features(audio_data)
                feature_vector = processor.create_feature_vector(features)
                features_list.append(feature_vector)
            except Exception as e:
                print(f"Error processing {audio_file}: {e}")
    
    return np.array(features_list)

def train_autoencoder(epochs: int = 50, batch_size: int = 16, learning_rate: float = 0.001):
    """Train LSTM Autoencoder on normal sound patterns"""
    
    # Load data
    print("Loading training data...")
    X = load_training_data()
    
    # Normalize
    mean = X.mean(axis=0)
    std = X.std(axis=0) + 1e-8
    X_norm = (X - mean) / std
    
    # Split data
    X_train, X_val = train_test_split(X_norm, test_size=0.2, random_state=42)
    
    # Convert to tensors
    X_train_tensor = torch.FloatTensor(X_train).unsqueeze(1)  # Add sequence dimension
    X_val_tensor = torch.FloatTensor(X_val).unsqueeze(1)
    
    # Create data loaders
    train_dataset = torch.utils.data.TensorDataset(X_train_tensor, X_train_tensor)
    val_dataset = torch.utils.data.TensorDataset(X_val_tensor, X_val_tensor)
    
    train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = torch.utils.data.DataLoader(val_dataset, batch_size=batch_size)
    
    # Initialize model
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = LSTMAutoencoder(input_dim=X.shape[1]).to(device)
    
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=5)
    
    # Training loop
    train_losses = []
    val_losses = []
    
    print(f"Training on {device}...")
    for epoch in range(epochs):
        # Training
        model.train()
        train_loss = 0
        for batch_x, batch_y in train_loader:
            batch_x, batch_y = batch_x.to(device), batch_y.to(device)
            
            optimizer.zero_grad()
            output = model(batch_x)
            loss = criterion(output, batch_y)
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
        
        train_loss /= len(train_loader)
        train_losses.append(train_loss)
        
        # Validation
        model.eval()
        val_loss = 0
        with torch.no_grad():
            for batch_x, batch_y in val_loader:
                batch_x, batch_y = batch_x.to(device), batch_y.to(device)
                output = model(batch_x)
                loss = criterion(output, batch_y)
                val_loss += loss.item()
        
        val_loss /= len(val_loader)
        val_losses.append(val_loss)
        
        scheduler.step(val_loss)
        
        if (epoch + 1) % 10 == 0:
            print(f"Epoch [{epoch+1}/{epochs}], Train Loss: {train_loss:.6f}, Val Loss: {val_loss:.6f}")
    
    # Calculate threshold (95th percentile of validation reconstruction errors)
    model.eval()
    reconstruction_errors = []
    with torch.no_grad():
        for batch_x, _ in val_loader:
            batch_x = batch_x.to(device)
            output = model(batch_x)
            errors = torch.mean((output - batch_x) ** 2, dim=[1, 2])
            reconstruction_errors.extend(errors.cpu().numpy())
    
    threshold = np.percentile(reconstruction_errors, 95)
    print(f"\nCalculated anomaly threshold: {threshold:.6f}")
    
    # Save model
    os.makedirs("models", exist_ok=True)
    checkpoint = {
        'model_state_dict': model.state_dict(),
        'input_dim': model.input_dim,
        'hidden_dim': model.hidden_dim,
        'latent_dim': model.latent_dim,
        'num_layers': model.num_layers,
        'threshold': threshold,
        'scaler_mean': mean,
        'scaler_std': std
    }
    torch.save(checkpoint, "models/autoencoder.pt")
    print("Model saved to models/autoencoder.pt")
    
    # Plot training curves
    plt.figure(figsize=(10, 5))
    plt.plot(train_losses, label='Train Loss')
    plt.plot(val_losses, label='Validation Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.title('Training History')
    plt.legend()
    plt.savefig('models/training_history.png')
    print("Training history saved to models/training_history.png")
    
    return model, threshold

if __name__ == "__main__":
    train_autoencoder(epochs=50, batch_size=16)
