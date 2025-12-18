import matplotlib.pyplot as plt
from flask import Blueprint, render_template, request
import pandas as pd
from app.mongo import mongo

visualization_bp = Blueprint('visualization', __name__)

@visualization_bp.route('/visualization', methods=['GET'])
def show_visualization():
    # Fetch climate data from MongoDB
    climate_data = mongo.db.climate_data.find()
    data = pd.DataFrame(climate_data)

    if not data.empty:
        plot_temperature_trend(data)
    
    return render_template('visualization.html', data=data)

def plot_temperature_trend(data):
    plt.figure(figsize=(10, 5))
    plt.plot(data['date'], data['temperature'], label='Temperature', color='blue')
    plt.xlabel('Date')
    plt.ylabel('Temperature (°C)')
    plt.title('Temperature Trend Over Time')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig('static/images/temperature_trend.png')  # Save the plot as an image
