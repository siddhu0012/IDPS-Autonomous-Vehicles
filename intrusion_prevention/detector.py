import logging
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split

# Logging Configuration
logging.basicConfig(filename='edge_computing.log', level=logging.INFO, format='%(asctime)s - %(message)s')

# Binary Classification Model for DDoS Detection
class DDoSDetector(nn.Module):
    def __init__(self):
        super(DDoSDetector, self).__init__()
        self.fc1 = nn.Linear(5, 64)
        self.fc2 = nn.Linear(64, 32)
        self.fc3 = nn.Linear(32, 1)  # Output layer for binary classification

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return torch.sigmoid(self.fc3(x))  # Use sigmoid for binary classification

# Train the Model
def train_anomaly_detection_model(data_path="network_traffic.csv"):
    df = pd.read_csv(data_path)
    X = df.drop(columns=["label"])  # Features
    y = df["label"].apply(lambda x: 1 if x == "attack" else 0)  # Binary classification

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    
    model = DDoSDetector()
    criterion = nn.BCELoss()  # Binary Cross-Entropy Loss
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    X_train_tensor = torch.tensor(X_train.values, dtype=torch.float32)
    y_train_tensor = torch.tensor(y_train.values, dtype=torch.float32).unsqueeze(-1)  # Adjust shape for BCELoss
    
    # Training Loop
    for epoch in range(10):  # Train for 10 epochs
        optimizer.zero_grad()
        output = model(X_train_tensor)
        loss = criterion(output, y_train_tensor)
        loss.backward()
        optimizer.step()
        logging.info(f"Epoch {epoch+1}, Loss: {loss.item()}")

    return model

# Intrusion Detection Class
class IntrusionDetector:
    def __init__(self):
        self.model = train_anomaly_detection_model()

    def detect_intrusion(self, packet):
        # Simulate feature extraction from packet
        features = np.random.rand(1, 5)  # Replace with real features
        features_tensor = torch.tensor(features, dtype=torch.float32)
        prediction = self.model(features_tensor)
        return "block" if prediction.item() > 0.5 else "allow"
