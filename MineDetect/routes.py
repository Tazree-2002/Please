from flask import Blueprint, render_template
from models import Terminal, BoatType, Trip, Route, WeatherData

# Create a blueprint for routes
main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

# Add more routes as needed
