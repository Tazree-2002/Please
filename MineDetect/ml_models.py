import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import xgboost as xgb
import joblib
import os
from app import db
from models import Trip, BoatType

class FuelPredictor:
    """Machine learning model for fuel consumption prediction"""

    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.encoders = {}
        self.is_trained = False

        # Try to load pre-trained models
        self.load_models()

    def prepare_features(self, data):
        """Prepare features for training or prediction"""
        features = {}

        # Numeric features
        features['distance_km'] = data.get('distance_km', 0)
        features['avg_speed'] = data.get('avg_speed', 15)
        features['current_speed'] = data.get('current_speed', 2.5)
        features['fuel_efficiency_factor'] = data.get('fuel_efficiency_factor', 1.0)

        # Categorical features
        features['boat_type'] = data.get('boat_type', 'medium')
        features['weather_condition'] = data.get('weather_condition', 'clear')

        return features

    def train_models(self, training_data):
        """Train multiple regression models"""
        if len(training_data) < 10:
            # Generate synthetic data for training if not enough real data is available
            print("Not enough real data. Generating synthetic data for training...")
            training_data = self.generate_synthetic_data(1000)

        if not training_data:
            print("No training data available. Cannot train models.")
            return

        # Prepare data for ML
        df = pd.DataFrame(training_data)
        X = df.drop('fuel_consumption', axis=1)
        y = df['fuel_consumption']

        # Encode categorical features
        for col in ['boat_type', 'weather_condition']:
            self.encoders[col] = LabelEncoder()
            X[col] = self.encoders[col].fit_transform(X[col])

        # Scale numeric features
        numeric_cols = ['distance_km', 'avg_speed', 'current_speed', 'fuel_efficiency_factor']
        self.scalers['numeric'] = StandardScaler()
        X[numeric_cols] = self.scalers['numeric'].fit_transform(X[numeric_cols])

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Train Linear Regression model
        lr_model = LinearRegression()
        lr_model.fit(X_train, y_train)
        self.models['linear_regression'] = lr_model

        # Train Random Forest model
        rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
        rf_model.fit(X_train, y_train)
        self.models['random_forest'] = rf_model

        # Train XGBoost model
        xgb_model = xgb.XGBRegressor(objective='reg:squarederror', n_estimators=100, random_state=42)
        xgb_model.fit(X_train, y_train)
        self.models['xgboost'] = xgb_model

        self.is_trained = True
        self.save_models()

        print("\n✅ All models trained and saved successfully.")
        print("───────────────────────────────────────────────")

    def predict(self, data):
        """Predict fuel consumption using the best model (Random Forest)"""
        if not self.is_trained:
            # Fallback to a simple physics-based model if ML models are not trained
            print("Models not trained, using a simple physics-based prediction.")
            return self.simple_prediction(data)

        # Prepare input data
        df = pd.DataFrame([self.prepare_features(data)])

        # Encode categorical features
        for col in ['boat_type', 'weather_condition']:
            if col in self.encoders:
                # Handle unknown labels
                known_labels = list(self.encoders[col].classes_)
                if df[col].iloc[0] not in known_labels:
                    df[col] = known_labels[0] # Fallback to first known label
                df[col] = self.encoders[col].transform(df[col])

        # Scale numeric features
        numeric_cols = ['distance_km', 'avg_speed', 'current_speed', 'fuel_efficiency_factor']
        df[numeric_cols] = self.scalers['numeric'].transform(df[numeric_cols])

        # Get prediction from the best model (Random Forest)
        prediction = self.models['random_forest'].predict(df)[0]
        return max(0, prediction) # Ensure no negative fuel consumption

    def simple_prediction(self, data):
        """A simple, rule-based fuel prediction for fallback"""
        base_efficiency = {
            'small': 1.5,
            'medium': 2.0,
            'large': 2.5
        }.get(data.get('boat_type', 'medium').lower(), 2.0)

        # Simple adjustment for weather
        weather_factor = {
            'clear': 1.0,
            'cloudy': 1.05,
            'rainy': 1.1,
            'stormy': 1.2
        }.get(data.get('weather_condition', 'clear').lower(), 1.0)

        distance = data.get('distance_km', 0)
        return distance * base_efficiency * weather_factor

    def save_models(self):
        """Save the trained models and scalers/encoders to disk"""
        joblib.dump(self.models, 'models/fuel_models.joblib')
        joblib.dump(self.scalers, 'models/fuel_scalers.joblib')
        joblib.dump(self.encoders, 'models/fuel_encoders.joblib')

    def load_models(self):
        """Load pre-trained models from disk"""
        try:
            self.models = joblib.load('models/fuel_models.joblib')
            self.scalers = joblib.load('models/fuel_scalers.joblib')
            self.encoders = joblib.load('models/fuel_encoders.joblib')
            self.is_trained = True
            print("Models loaded from disk. Status: Trained")
        except FileNotFoundError:
            print("Status: Will train models on first route request")
            print("Training Data: Physics-based synthetic data (1000 samples)")
            print("Models: Linear Regression, Random Forest, XGBoost")
            print("───────────────────────────────────────────────\n")
            self.is_trained = False

    def generate_synthetic_data(self, num_samples=1000):
        """Generate synthetic data for model training"""
        np.random.seed(42)
        data = []
        boat_types = ['Small Launch', 'Medium Launch', 'Large Launch']
        weather_conditions = ['clear', 'cloudy', 'rainy', 'stormy']

        for _ in range(num_samples):
            boat_type = np.random.choice(boat_types)
            weather = np.random.choice(weather_conditions)
            distance = np.random.uniform(10, 200)
            avg_speed = np.random.uniform(15, 30)
            current_speed = np.random.uniform(1.5, 5.0)
            
            # Simple formula for fuel consumption
            base_fuel = distance * (avg_speed / 15.0) * (2.0 if 'Launch' in boat_type else 1.5)
            weather_factor = 1.0
            if weather == 'cloudy': weather_factor = 1.05
            elif weather == 'rainy': weather_factor = 1.1
            elif weather == 'stormy': weather_factor = 1.2

            fuel_consumption = (base_fuel * weather_factor) + np.random.normal(0, base_fuel * 0.1)
            fuel_consumption = max(1.0, fuel_consumption)

            data.append({
                'distance_km': distance,
                'avg_speed': avg_speed,
                'current_speed': current_speed,
                'fuel_efficiency_factor': 1.0, # Not used in synthetic data
                'boat_type': boat_type,
                'weather_condition': weather,
                'fuel_consumption': fuel_consumption
            })
        return data

def train_and_save_models():
    """Train and save ML models using database data"""
    # Get trip data from database
    trips = Trip.query.filter(Trip.actual_fuel_used.isnot(None)).all()

    training_data = []
    for trip in trips:
        boat_type = trip.boat_type.name if trip.boat_type else 'medium'

        # Calculate approximate distance (simplified)
        distance = ((trip.to_terminal.latitude - trip.from_terminal.latitude) ** 2 +
                   (trip.to_terminal.longitude - trip.from_terminal.longitude) ** 2) ** 0.5 * 111  # Rough km conversion

        training_data.append({
            'distance_km': distance,
            'avg_speed': trip.boat_type.avg_speed_kmh if trip.boat_type else 20,
            'current_speed': trip.current_speed or 2.5,
            'fuel_efficiency_factor': trip.boat_type.fuel_efficiency_factor if trip.boat_type else 1.0,
            'boat_type': boat_type,
            'weather_condition': trip.weather_condition or 'clear',
            'fuel_consumption': trip.actual_fuel_used
        })

    predictor = FuelPredictor()
    predictor.train_models(training_data)
