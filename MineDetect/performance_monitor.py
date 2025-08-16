import time
import psutil
import threading
from datetime import datetime
import numpy as np
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             mean_squared_error, mean_absolute_error)


class PerformanceMonitor:
    """Comprehensive system and ML performance monitor"""
    
    def __init__(self):
        self.start_time = time.time()
        self.request_count = 0
        self.prediction_times = []
        self.route_calculation_times = []
        self.training_times = []
        self.inference_times = []
        
        # Initialize ML Performance Metrics Storage
        self.ml_metrics = {
            'accuracy_scores': [],
            'mse_scores': [],
            'mae_scores': []
        }
        
        # Start memory tracking
        self.mem_usage = []

    def log_request(self):
        """Log a new request"""
        self.request_count += 1

    def log_prediction_time(self, duration):
        """Log ML prediction time"""
        self.prediction_times.append(duration)

    def log_route_calculation_time(self, duration):
        """Log route calculation time"""
        self.route_calculation_times.append(duration)

    def log_training_time(self, duration):
        """Log model training time"""
        self.training_times.append(duration)

    def log_ml_prediction_metrics(self, predicted, actual):
        """Log ML performance metrics"""
        self.ml_metrics['accuracy_scores'].append(accuracy_score(actual, predicted))
        self.ml_metrics['mse_scores'].append(mean_squared_error(actual, predicted))
        self.ml_metrics['mae_scores'].append(mean_absolute_error(actual, predicted))

    def print_live_metrics(self):
        """Print live metrics"""
        current_time = time.time() - self.start_time
        print("\nLive Metrics:")
        print(f"Total Requests: {self.request_count}")
        print(f"Uptime: {current_time:.2f}s")
        print(f"Predictions Made: {len(self.prediction_times)}")
        print(f"Current Memory Usage: {psutil.virtual_memory().percent}%")

    def start_monitoring(self):
        """Start comprehensive performance monitoring"""
        def live_monitor():
            while True:
                time.sleep(60)  # Live updates every minute
                self.print_live_metrics()
        
        live_thread = threading.Thread(target=live_monitor, daemon=True)
        live_thread.start()
        print("📊 Live Performance Monitoring: ACTIVE")
        
# Create an instance of PerformanceMonitor and start monitoring
performance_monitor = PerformanceMonitor()
performance_monitor.start_monitoring()