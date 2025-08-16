from app import db

class Terminal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(10), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    division = db.Column(db.String(50), nullable=False)
    district = db.Column(db.String(50), nullable=False)
    river_name = db.Column(db.String(50), nullable=False)
    annual_traffic = db.Column(db.Integer, nullable=False)
    facilities = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False)

class BoatType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    type = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)

class Trip(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    terminal_id = db.Column(db.Integer, db.ForeignKey('terminal.id'), nullable=False)
    boat_type_id = db.Column(db.Integer, db.ForeignKey('boat_type.id'), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    passengers = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)

class Route(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    start_terminal_id = db.Column(db.Integer, db.ForeignKey('terminal.id'), nullable=False)
    end_terminal_id = db.Column(db.Integer, db.ForeignKey('terminal.id'), nullable=False)
    distance = db.Column(db.Float, nullable=False)
    duration = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)

class WeatherData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    terminal_id = db.Column(db.Integer, db.ForeignKey('terminal.id'), nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    wind_speed = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)

# Add other models as needed
