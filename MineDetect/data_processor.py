import pandas as pd
from app import db
from models import Terminal, BoatType, Trip, Route, WeatherData  # Import all relevant models

def load_data_from_csv():
    # Load data from CSV files and insert into the database
    try:
        # Load terminal data
        terminal_data = pd.read_csv('terminals.csv')
        for index, row in terminal_data.iterrows():
            terminal = Terminal(
                name=row['name'],
                code=row['code'],
                latitude=row['latitude'],
                longitude=row['longitude'],
                division=row['division'],
                district=row['district'],
                river_name=row['river_name'],
                annual_traffic=row['annual_traffic'],
                facilities=row['facilities'],
                created_at=row['created_at']
            )
            db.session.add(terminal)

        # Load boat type data
        boat_data = pd.read_csv('boat_types.csv')
        for index, row in boat_data.iterrows():
            boat_type = BoatType(
                name=row['name'],
                capacity=row['capacity'],
                type=row['type'],
                created_at=row['created_at']
            )
            db.session.add(boat_type)

        # Load trip data
        trip_data = pd.read_csv('trips.csv')
        for index, row in trip_data.iterrows():
            trip = Trip(
                terminal_id=row['terminal_id'],
                boat_type_id=row['boat_type_id'],
                date=row['date'],
                passengers=row['passengers'],
                created_at=row['created_at']
            )
            db.session.add(trip)

        # Load route data
        route_data = pd.read_csv('routes.csv')
        for index, row in route_data.iterrows():
            route = Route(
                start_terminal_id=row['start_terminal_id'],
                end_terminal_id=row['end_terminal_id'],
                distance=row['distance'],
                duration=row['duration'],
                created_at=row['created_at']
            )
            db.session.add(route)

        # Load weather data
        weather_data = pd.read_csv('weather_data.csv')
        for index, row in weather_data.iterrows():
            weather = WeatherData(
                terminal_id=row['terminal_id'],
                temperature=row['temperature'],
                humidity=row['humidity'],
                wind_speed=row['wind_speed'],
                created_at=row['created_at']
            )
            db.session.add(weather)

        db.session.commit()
        print("✅ All data loaded successfully!")
    except Exception as e:
        print(f"❌ An error occurred during CSV data loading: {e}")
