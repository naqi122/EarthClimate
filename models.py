import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def load_and_train_model(file_path):
    file_path = 'data/climate_data.csv'  # Replace with the actual path
    data = pd.read_csv(file_path)
    features = data[['temperature', 'humidity', 'co2_levels']]
    target = data['temperature']
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(features, target)
    
    return model
