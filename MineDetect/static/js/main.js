// River Navigation System - Main JavaScript
// Advanced interactivity and utility functions

document.addEventListener('DOMContentLoaded', function() {
    initializeApplication();
});

// Application Initialization
function initializeApplication() {
    setupNavigationEffects();
    setupFormValidations();
    setupTooltips();
    setupChartInteractions();
    setupRealTimeUpdates();
    initializeMapFeatures();
    setupPerformanceMonitoring();
}

// Navigation Effects
function setupNavigationEffects() {
    // Active page highlighting
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Enhanced Form Validations
function setupFormValidations() {
    // Route planning form validation
    const routeForm = document.getElementById('routeForm');
    if (routeForm) {
        setupRouteFormValidation(routeForm);
    }

    // Real-time fuel calculation
    const fuelInput = document.getElementById('fuel_amount');
    const boatSelect = document.getElementById('boat_type');
    
    if (fuelInput && boatSelect) {
        setupFuelValidation(fuelInput, boatSelect);
    }

    // Terminal selection validation
    setupTerminalValidation();
}

function setupRouteFormValidation(form) {
    form.addEventListener('submit', function(e) {
        if (!validateRouteForm()) {
            e.preventDefault();
            return false;
        }
        
        showLoadingState();
    });
}

function validateRouteForm() {
    const fromTerminal = document.getElementById('from_terminal').value;
    const toTerminal = document.getElementById('to_terminal').value;
    const fuelAmount = parseFloat(document.getElementById('fuel_amount').value);
    const travelDate = document.getElementById('travel_date').value;
    
    // Check for same terminals
    if (fromTerminal === toTerminal) {
        showAlert('error', 'Please select different departure and destination terminals.');
        return false;
    }
    
    // Check date is not in past
    const selectedDate = new Date(travelDate);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (selectedDate < today) {
        showAlert('error', 'Travel date cannot be in the past.');
        return false;
    }
    
    // Check fuel amount
    if (fuelAmount <= 0) {
        showAlert('error', 'Please enter a valid fuel amount.');
        return false;
    }
    
    return true;
}

function setupFuelValidation(fuelInput, boatSelect) {
    function validateFuel() {
        const fuelAmount = parseFloat(fuelInput.value);
        const selectedOption = boatSelect.options[boatSelect.selectedIndex];
        
        if (selectedOption.value && fuelAmount) {
            const capacity = parseFloat(selectedOption.getAttribute('data-capacity'));
            const fuelWarning = document.getElementById('fuel-warning');
            
            // Remove existing warnings
            if (fuelWarning) fuelWarning.remove();
            
            if (fuelAmount > capacity) {
                showFuelWarning('danger', `Fuel amount exceeds tank capacity (${capacity}L)`);
                fuelInput.classList.add('is-invalid');
            } else if (fuelAmount < capacity * 0.2) {
                showFuelWarning('warning', 'Low fuel amount may not be sufficient for long trips');
                fuelInput.classList.remove('is-invalid');
                fuelInput.classList.add('is-warning');
            } else {
                fuelInput.classList.remove('is-invalid', 'is-warning');
            }
        }
    }
    
    fuelInput.addEventListener('input', validateFuel);
    boatSelect.addEventListener('change', validateFuel);
}

function showFuelWarning(type, message) {
    const fuelGroup = document.getElementById('fuel_amount').parentElement;
    const warning = document.createElement('div');
    warning.id = 'fuel-warning';
    warning.className = `alert alert-${type} mt-2`;
    warning.innerHTML = `<i class="fas fa-exclamation-triangle me-2"></i>${message}`;
    fuelGroup.appendChild(warning);
}

function setupTerminalValidation() {
    const fromSelect = document.getElementById('from_terminal');
    const toSelect = document.getElementById('to_terminal');
    
    if (fromSelect && toSelect) {
        function updateTerminalOptions() {
            const fromValue = fromSelect.value;
            const toValue = toSelect.value;
            
            // Reset styles
            fromSelect.classList.remove('is-invalid');
            toSelect.classList.remove('is-invalid');
            
            // Check for same selection
            if (fromValue && toValue && fromValue === toValue) {
                fromSelect.classList.add('is-invalid');
                toSelect.classList.add('is-invalid');
            }
            
            // Estimate distance if both selected
            if (fromValue && toValue && fromValue !== toValue) {
                estimateRoutePreview(fromValue, toValue);
            }
        }
        
        fromSelect.addEventListener('change', updateTerminalOptions);
        toSelect.addEventListener('change', updateTerminalOptions);
    }
}

// Route Preview Estimation
function estimateRoutePreview(fromId, toId) {
    // Simple distance estimation based on coordinates
    // In a real app, this would call the backend API
    const previewDiv = document.getElementById('route-preview');
    if (previewDiv) {
        previewDiv.innerHTML = `
            <div class="alert alert-info">
                <i class="fas fa-info-circle me-2"></i>
                <strong>Route Preview:</strong> Calculating optimal path...
                <div class="spinner-border spinner-border-sm ms-2" role="status"></div>
            </div>
        `;
        
        // Simulate API call
        setTimeout(() => {
            previewDiv.innerHTML = `
                <div class="alert alert-success">
                    <i class="fas fa-check-circle me-2"></i>
                    <strong>Route Found:</strong> Estimated distance ~85km, fuel ~45L
                </div>
            `;
        }, 1500);
    }
}

// Tooltips and Popovers
function setupTooltips() {
    // Initialize Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Add custom tooltips for complex elements
    addCustomTooltips();
}

function addCustomTooltips() {
    // ML accuracy tooltips
    const accuracyElements = document.querySelectorAll('.accuracy-score');
    accuracyElements.forEach(element => {
        element.title = 'Prediction accuracy based on historical data analysis';
        new bootstrap.Tooltip(element);
    });

    // Fuel efficiency tooltips
    const fuelElements = document.querySelectorAll('.fuel-metric');
    fuelElements.forEach(element => {
        element.title = 'Fuel consumption calculated using ML regression models';
        new bootstrap.Tooltip(element);
    });
}

// Chart Interactions
function setupChartInteractions() {
    // Chart click handlers
    document.addEventListener('click', function(e) {
        if (e.target.closest('canvas')) {
            const canvas = e.target.closest('canvas');
            handleChartClick(canvas, e);
        }
    });

    // Chart hover effects
    setupChartHoverEffects();
}

function handleChartClick(canvas, event) {
    const chartId = canvas.id;
    console.log(`Chart clicked: ${chartId}`);
    
    // Add specific chart interactions here
    switch(chartId) {
        case 'performanceChart':
            showPerformanceDetails();
            break;
        case 'accuracyChart':
            showAccuracyBreakdown();
            break;
        default:
            break;
    }
}

function setupChartHoverEffects() {
    const chartCanvases = document.querySelectorAll('canvas');
    chartCanvases.forEach(canvas => {
        canvas.addEventListener('mouseenter', function() {
            this.style.cursor = 'pointer';
        });
        
        canvas.addEventListener('mouseleave', function() {
            this.style.cursor = 'default';
        });
    });
}

// Real-time Updates
function setupRealTimeUpdates() {
    // Update timestamps
    updateTimestamps();
    setInterval(updateTimestamps, 60000); // Update every minute

    // System status monitoring
    monitorSystemStatus();
    setInterval(monitorSystemStatus, 30000); // Check every 30 seconds

    // Performance metrics
    updatePerformanceMetrics();
    setInterval(updatePerformanceMetrics, 10000); // Update every 10 seconds
}

function updateTimestamps() {
    const timestampElements = document.querySelectorAll('.timestamp');
    timestampElements.forEach(element => {
        const timeValue = element.getAttribute('data-time');
        if (timeValue) {
            element.textContent = formatRelativeTime(new Date(timeValue));
        }
    });
}

function monitorSystemStatus() {
    // Check database connectivity
    checkDatabaseStatus();
    
    // Check ML model status
    checkMLModelStatus();
    
    // Check external APIs
    checkExternalAPIs();
}

function checkDatabaseStatus() {
    const statusElement = document.querySelector('.db-status');
    if (statusElement) {
        // Simulate status check
        statusElement.className = 'db-status text-success';
        statusElement.innerHTML = '<i class="fas fa-check-circle me-1"></i>Online';
    }
}

function checkMLModelStatus() {
    const statusElement = document.querySelector('.ml-status');
    if (statusElement) {
        statusElement.className = 'ml-status text-success';
        statusElement.innerHTML = '<i class="fas fa-brain me-1"></i>Ready';
    }
}

function checkExternalAPIs() {
    const statusElement = document.querySelector('.api-status');
    if (statusElement) {
        // Simulate varying API status
        const statuses = ['success', 'warning', 'danger'];
        const messages = ['Available', 'Limited', 'Unavailable'];
        const icons = ['check-circle', 'exclamation-triangle', 'times-circle'];
        
        const randomIndex = Math.floor(Math.random() * 3);
        statusElement.className = `api-status text-${statuses[randomIndex]}`;
        statusElement.innerHTML = `<i class="fas fa-${icons[randomIndex]} me-1"></i>${messages[randomIndex]}`;
    }
}

// Map Features
function initializeMapFeatures() {
    const mapContainer = document.getElementById('route-map');
    if (mapContainer) {
        setupMapInteractions(mapContainer);
    }
}

function setupMapInteractions(container) {
    // Add map controls if folium map is present
    container.addEventListener('load', function() {
        addMapControls();
    });

    // Fallback for when map fails to load
    setTimeout(() => {
        if (container.children.length === 0) {
            showMapFallback(container);
        }
    }, 5000);
}

function addMapControls() {
    // Add custom controls to the map
    console.log('Map loaded successfully');
}

function showMapFallback(container) {
    container.innerHTML = `
        <div class="d-flex align-items-center justify-content-center h-100 bg-light border rounded">
            <div class="text-center">
                <i class="fas fa-map fa-4x text-muted mb-3"></i>
                <h5 class="text-muted">Map Temporarily Unavailable</h5>
                <p class="text-muted">Route visualization will be available once the map service is restored.</p>
                <button class="btn btn-primary" onclick="retryMapLoad()">
                    <i class="fas fa-refresh me-2"></i>Retry
                </button>
            </div>
        </div>
    `;
}

function retryMapLoad() {
    location.reload();
}

// Performance Monitoring
function setupPerformanceMonitoring() {
    // Monitor page load time
    window.addEventListener('load', function() {
        if (performance.timing.loadEventEnd > 0 && performance.timing.navigationStart > 0) {
            const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
            if (loadTime > 0) {
                console.log(`Page loaded in ${loadTime}ms`);
                trackPerformance('page_load', loadTime);
            }
        }
    });

    // Monitor AJAX requests
    monitorAJAXPerformance();
}

function trackPerformance(metric, value) {
    // In a real application, send to analytics service
    console.log(`Performance metric: ${metric} = ${value}`);
}

function monitorAJAXPerformance() {
    // Override fetch to monitor API calls
    const originalFetch = window.fetch;
    window.fetch = function(...args) {
        const startTime = performance.now();
        return originalFetch.apply(this, args)
            .then(response => {
                const endTime = performance.now();
                trackPerformance('api_call', endTime - startTime);
                return response;
            });
    };
}

// Utility Functions
function showAlert(type, message) {
    const alertContainer = document.createElement('div');
    alertContainer.className = `alert alert-${type} alert-dismissible fade show`;
    alertContainer.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    const container = document.querySelector('.container-fluid') || document.body;
    container.insertBefore(alertContainer, container.firstChild);

    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (alertContainer.parentNode) {
            alertContainer.remove();
        }
    }, 5000);
}

function showLoadingState() {
    const submitBtn = document.querySelector('button[type="submit"]');
    if (submitBtn) {
        const originalText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing...';
        submitBtn.disabled = true;

        // Store original text for restoration
        submitBtn.setAttribute('data-original-text', originalText);
    }
}

function hideLoadingState() {
    const submitBtn = document.querySelector('button[type="submit"]');
    if (submitBtn) {
        const originalText = submitBtn.getAttribute('data-original-text');
        if (originalText) {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    }
}

function formatRelativeTime(date) {
    const now = new Date();
    const diffInSeconds = Math.floor((now - date) / 1000);

    if (diffInSeconds < 60) return 'Just now';
    if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)} minutes ago`;
    if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)} hours ago`;
    return `${Math.floor(diffInSeconds / 86400)} days ago`;
}

function updatePerformanceMetrics() {
    // Update system metrics display
    const metricsElements = document.querySelectorAll('.performance-metric');
    metricsElements.forEach(element => {
        const metricType = element.getAttribute('data-metric');
        updateMetricValue(element, metricType);
    });
}

function updateMetricValue(element, metricType) {
    // Simulate real-time metrics
    switch(metricType) {
        case 'response_time':
            element.textContent = `${(Math.random() * 2 + 0.5).toFixed(1)}s`;
            break;
        case 'accuracy':
            element.textContent = `${(95 + Math.random() * 3).toFixed(1)}%`;
            break;
        case 'fuel_efficiency':
            element.textContent = `${(96 + Math.random() * 2).toFixed(1)}%`;
            break;
        default:
            break;
    }
}

// Modal Interactions
function showPerformanceDetails() {
    const modal = new bootstrap.Modal(document.getElementById('performanceModal') || createPerformanceModal());
    modal.show();
}

function showAccuracyBreakdown() {
    const modal = new bootstrap.Modal(document.getElementById('accuracyModal') || createAccuracyModal());
    modal.show();
}

function createPerformanceModal() {
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.id = 'performanceModal';
    modal.innerHTML = `
        <div class="modal-dialog modal-lg">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title"><i class="fas fa-chart-line me-2"></i>Performance Details</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <p>Detailed performance metrics and trends will be displayed here.</p>
                </div>
            </div>
        </div>
    `;
    document.body.appendChild(modal);
    return modal;
}

function createAccuracyModal() {
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.id = 'accuracyModal';
    modal.innerHTML = `
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title"><i class="fas fa-bullseye me-2"></i>Accuracy Breakdown</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <p>ML model accuracy breakdown by algorithm and feature importance.</p>
                </div>
            </div>
        </div>
    `;
    document.body.appendChild(modal);
    return modal;
}

// Export functions for global access
window.RiverNavSystem = {
    showAlert,
    showLoadingState,
    hideLoadingState,
    retryMapLoad,
    estimateRoutePreview,
    updatePerformanceMetrics
};

// Error Handling
window.addEventListener('error', function(e) {
    console.error('JavaScript Error:', e.error);
    showAlert('danger', 'An unexpected error occurred. Please refresh the page.');
});

// Unhandled Promise Rejections
window.addEventListener('unhandledrejection', function(e) {
    console.error('Unhandled Promise Rejection:', e.reason);
    showAlert('warning', 'A network request failed. Please check your connection.');
});
