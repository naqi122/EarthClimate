import pandas as pd
from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

# Load the climate data
def load_data(file_path):
    file_path = 'data/climate_data.csv'  # Replace with the actual path
    data = pd.read_csv(file_path)
    return data

# Function to train the Random Forest model for temperature prediction
def train_trend_prediction_model(data):
    features = data[['humidity', 'co2_levels']]  # Use humidity and CO2 levels to predict temperature
    target = data['temperature']
    
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
    
    # Initialize and train the model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Model accuracy
    accuracy = model.score(X_test, y_test)
    print(f"Random Forest Prediction Model Accuracy: {accuracy * 100:.2f}%")
    
    return model

# Function to detect anomalies using Isolation Forest
def detect_anomalies(data):
    features = data[['temperature', 'humidity', 'co2_levels']]
    
    # Initialize and train Isolation Forest
    iso_forest = IsolationForest(contamination=0.05)  # Set contamination level for outlier detection
    data['anomaly'] = iso_forest.fit_predict(features)
    
    # Mark anomalies
    anomalies = data[data['anomaly'] == -1]
    
    print(f"Anomalies detected: {len(anomalies)}")
    return anomalies

# Function to visualize correlations
def visualize_correlations(data):
    correlation_matrix = data[['temperature', 'humidity', 'co2_levels']].corr()
    
    # Plot the heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
    plt.title('Correlation between Climate Variables')
    plt.show()

# Example usage of the functions
if __name__ == "__main__":
    # Load climate data
    file_path = 'climate_data.csv'  # Replace with the actual path
    climate_data = load_data(file_path)
    
    # Train trend prediction model
    trend_model = train_trend_prediction_model(climate_data)
    
    # Detect anomalies
    anomalies = detect_anomalies(climate_data)
    
    # Visualize correlations
    visualize_correlations(climate_data)
