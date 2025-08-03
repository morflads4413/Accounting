// Main JavaScript for Accounting System

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Format currency inputs
    var currencyInputs = document.querySelectorAll('.currency-input');
    currencyInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            var value = parseFloat(this.value) || 0;
            this.value = value.toFixed(2);
        });
    });

    // Confirm delete actions
    var deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });

    // Auto-save forms
    var autoSaveForms = document.querySelectorAll('.auto-save');
    autoSaveForms.forEach(function(form) {
        var inputs = form.querySelectorAll('input, select, textarea');
        inputs.forEach(function(input) {
            input.addEventListener('change', function() {
                saveFormData(form);
            });
        });
    });

    // Search functionality
    var searchInputs = document.querySelectorAll('.search-input');
    searchInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            var searchTerm = this.value.toLowerCase();
            var table = this.closest('.card').querySelector('table');
            if (table) {
                var rows = table.querySelectorAll('tbody tr');
                rows.forEach(function(row) {
                    var text = row.textContent.toLowerCase();
                    if (text.includes(searchTerm)) {
                        row.style.display = '';
                    } else {
                        row.style.display = 'none';
                    }
                });
            }
        });
    });

    // Date picker initialization
    var dateInputs = document.querySelectorAll('.date-input');
    dateInputs.forEach(function(input) {
        input.type = 'date';
    });

    // Number formatting
    var numberInputs = document.querySelectorAll('.number-input');
    numberInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            var value = parseFloat(this.value) || 0;
            this.value = value.toLocaleString();
        });
    });

    // Loading states for buttons
    var submitButtons = document.querySelectorAll('.btn-submit');
    submitButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            this.disabled = true;
            this.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...';
        });
    });

    // Collapsible sections
    var collapseButtons = document.querySelectorAll('.collapse-toggle');
    collapseButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var target = document.querySelector(this.getAttribute('data-target'));
            if (target) {
                target.classList.toggle('show');
                this.classList.toggle('collapsed');
            }
        });
    });

    // Print functionality
    var printButtons = document.querySelectorAll('.btn-print');
    printButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            window.print();
        });
    });

    // Export functionality
    var exportButtons = document.querySelectorAll('.btn-export');
    exportButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var format = this.getAttribute('data-format') || 'pdf';
            var url = this.getAttribute('data-url');
            if (url) {
                window.open(url + '?format=' + format, '_blank');
            }
        });
    });

    // Real-time updates
    if (typeof EventSource !== 'undefined') {
        var eventSource = new EventSource('/api/updates/');
        eventSource.onmessage = function(event) {
            var data = JSON.parse(event.data);
            updateDashboard(data);
        };
    }

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + S to save
        if ((e.ctrlKey || e.metaKey) && e.key === 's') {
            e.preventDefault();
            var saveButton = document.querySelector('.btn-save');
            if (saveButton) {
                saveButton.click();
            }
        }

        // Ctrl/Cmd + N for new item
        if ((e.ctrlKey || e.metaKey) && e.key === 'n') {
            e.preventDefault();
            var newButton = document.querySelector('.btn-new');
            if (newButton) {
                newButton.click();
            }
        }

        // Escape to close modals
        if (e.key === 'Escape') {
            var modals = document.querySelectorAll('.modal.show');
            modals.forEach(function(modal) {
                var modalInstance = bootstrap.Modal.getInstance(modal);
                if (modalInstance) {
                    modalInstance.hide();
                }
            });
        }
    });
});

// Utility functions
function saveFormData(form) {
    var formData = new FormData(form);
    var data = {};
    for (var [key, value] of formData.entries()) {
        data[key] = value;
    }
    
    // Save to localStorage as backup
    localStorage.setItem('form_backup_' + form.id, JSON.stringify(data));
    
    // Show save indicator
    var saveIndicator = form.querySelector('.save-indicator');
    if (saveIndicator) {
        saveIndicator.textContent = 'Saved';
        saveIndicator.classList.add('text-success');
        setTimeout(function() {
            saveIndicator.textContent = '';
            saveIndicator.classList.remove('text-success');
        }, 2000);
    }
}

function updateDashboard(data) {
    // Update dashboard metrics
    if (data.monthly_income !== undefined) {
        var incomeElement = document.querySelector('#monthly-income');
        if (incomeElement) {
            incomeElement.textContent = '$' + parseFloat(data.monthly_income).toFixed(2);
        }
    }
    
    if (data.monthly_expenses !== undefined) {
        var expensesElement = document.querySelector('#monthly-expenses');
        if (expensesElement) {
            expensesElement.textContent = '$' + parseFloat(data.monthly_expenses).toFixed(2);
        }
    }
    
    // Update charts if they exist
    if (window.financialChart && data.chart_data) {
        window.financialChart.data.datasets[0].data = data.chart_data.income;
        window.financialChart.data.datasets[1].data = data.chart_data.expenses;
        window.financialChart.update();
    }
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatNumber(number) {
    return new Intl.NumberFormat('en-US').format(number);
}

function formatDate(date) {
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    }).format(new Date(date));
}

// AJAX utility functions
function ajaxRequest(url, method, data, successCallback, errorCallback) {
    var xhr = new XMLHttpRequest();
    xhr.open(method, url, true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.setRequestHeader('X-CSRFToken', getCookie('csrftoken'));
    
    xhr.onload = function() {
        if (xhr.status >= 200 && xhr.status < 300) {
            if (successCallback) {
                successCallback(JSON.parse(xhr.responseText));
            }
        } else {
            if (errorCallback) {
                errorCallback(xhr.status, xhr.responseText);
            }
        }
    };
    
    xhr.onerror = function() {
        if (errorCallback) {
            errorCallback(0, 'Network error');
        }
    };
    
    xhr.send(JSON.stringify(data));
}

function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Chart utilities
function createChart(canvasId, type, data, options) {
    var canvas = document.getElementById(canvasId);
    if (canvas) {
        var ctx = canvas.getContext('2d');
        return new Chart(ctx, {
            type: type,
            data: data,
            options: options
        });
    }
    return null;
}

// Notification system
function showNotification(message, type) {
    var alertClass = 'alert-' + (type || 'info');
    var alertHtml = `
        <div class="alert ${alertClass} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    var container = document.querySelector('.notifications-container') || document.body;
    container.insertAdjacentHTML('afterbegin', alertHtml);
    
    // Auto-remove after 5 seconds
    setTimeout(function() {
        var alert = container.querySelector('.alert');
        if (alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }
    }, 5000);
} 