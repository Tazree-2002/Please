from app import app, db
from ml_models import FuelPredictor
from models import Terminal, BoatType, Trip, Route, WeatherData  # Ensure all models are imported
import os
import data_processor

# --- Consolidated Database cleanup and setup at application entry point ---
db_path = 'river_navigation.db'
if os.path.exists(db_path):
    try:
        os.remove(db_path)
        print(f"✅ Old database file '{db_path}' deleted successfully.")
    except OSError as e:
        print(f"⚠️  Error deleting database file: {e}")
        print("Please close all processes that may be using the database file and try again.")

with app.app_context():
    print("🏗️  Creating new database tables from models...")
    import models  # Explicitly import models here to ensure it's fresh
    db.create_all()
    print("✅ Database tables created successfully.")
    
    # Load all data from CSVs into the new database
    data_processor.load_data_from_csv()

def print_startup_banner():
    """Print detailed startup information"""
    print("\n" + "=" * 80)
    print("🚢 BANGLADESH RIVER NAVIGATION SYSTEM")
    print("=" * 80)
    print("🤖 Machine Learning Engine: ACTIVE")
    print("🗺️  Route Optimization: NetworkX + A* Algorithm")
    print("📊 Database: SQLite with SQLAlchemy ORM")
    print("🌐 Web Interface: Flask + Bootstrap")
    print("=" * 80)
    
    predictor = FuelPredictor()
    
    # Database statistics
    try:
        with app.app_context():
            terminal_count = Terminal.query.count()
            boat_count = BoatType.query.count()
            trip_count = Trip.query.count()
            route_count = Route.query.count()
            weather_count = WeatherData.query.count()
            
            print(f"\n📈 DATABASE STATISTICS:")
            print(f"───────────────────────────────────────────────")
            print(f"Terminals: {terminal_count}")
            print(f"Boat Types: {boat_count}")
            print(f"Historical Trips: {trip_count}")
            print(f"Routes: {route_count}")
            print(f"Weather Data: {weather_count}")
            print(f"Model Status: {'Trained' if predictor.is_trained else 'Will train on first use'}")
            print(f"───────────────────────────────────────────────")
    except Exception as e:
        print(f"⚠️  Database connection: {str(e)}")
    
    print(f"\n🌍 SERVER STARTING:")
    print(f"───────────────────────────────────────────────")
    print(f"Host: 0.0.0.0")
    print(f"Port: 5000")
    print(f"Debug Mode: ON")
    print(f"Access URL: https://{os.environ.get('REPL_SLUG', 'your-repl')}-{os.environ.get('REPL_OWNER', 'username')}.replit.app")
    
    # System performance at startup
    try:
        import psutil
        print(f"\n💻 SYSTEM STATUS AT STARTUP:")
        print(f"───────────────────────────────────────────────")
        print(f"Available Memory: {psutil.virtual_memory().available / (1024**3):.1f} GB")
        print(f"CPU Cores: {psutil.cpu_count()}")
        print(f"System Load: {psutil.cpu_percent(interval=0.1):.1f}%")
    except ImportError:
        print("System stats not available (psutil not found).")
    print(f"───────────────────────────────────────────────")

if __name__ == '__main__':
    print_startup_banner()
    app.run(host='0.0.0.0', port=5000, debug=True)
