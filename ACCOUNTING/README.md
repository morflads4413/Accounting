# Accounting System - Django Application

A comprehensive accounting system built with Django, similar to QuickBooks, featuring general ledger management, inventory tracking, payroll processing, and financial reporting.

## Features

### 🏦 General Ledger
- **Chart of Accounts**: Hierarchical account structure with customizable account types
- **Double-Entry Bookkeeping**: Complete journal entry system with debit/credit validation
- **Transaction Management**: Record and track all financial transactions
- **Customer & Vendor Management**: Manage accounts receivable and payable

### 📦 Inventory Management
- **Product Catalog**: Complete product management with SKUs, categories, and pricing
- **Stock Tracking**: Real-time inventory levels with reorder point alerts
- **Purchase Orders**: Create and manage purchase orders with vendors
- **Stock Movements**: Track all inventory movements (in, out, adjustments)

### 👥 Payroll Processing
- **Employee Management**: Complete employee records with tax and bank information
- **Time Tracking**: Employee time sheets with approval workflow
- **Payroll Calculation**: Automated payroll processing with tax deductions
- **Payroll Reports**: Detailed payroll reports and tax filings

### 📊 Financial Reporting
- **Balance Sheet**: Real-time balance sheet with asset, liability, and equity tracking
- **Income Statement**: Profit and loss statements with period comparisons
- **Cash Flow**: Cash flow analysis and forecasting
- **Custom Reports**: Generate custom financial reports in multiple formats

### 🔐 Security & User Management
- **Role-Based Access**: Different user roles (admin, accountant, manager)
- **Audit Trails**: Complete audit trail for all financial transactions
- **Data Backup**: Automatic data backup and recovery
- **Multi-Company Support**: Support for multiple companies/entities

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: Bootstrap 5, Chart.js
- **Authentication**: Django Allauth
- **Forms**: Django Crispy Forms
- **API**: Django REST Framework
- **Reports**: ReportLab, OpenPyXL

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd accounting-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create a .env file
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DATABASE_URL=sqlite:///db.sqlite3
   ```

5. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Access the application**
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Admin interface: `http://127.0.0.1:8000/admin/`

## Project Structure

```
accounting-system/
├── accounting_system/          # Main Django project
│   ├── settings.py            # Project settings
│   ├── urls.py                # Main URL configuration
│   └── wsgi.py                # WSGI configuration
├── accounts/                  # User management app
│   ├── models.py              # Custom user model
│   ├── admin.py               # Admin interface
│   └── views.py               # User views
├── core/                      # Core functionality
│   ├── views.py               # Dashboard and home views
│   └── urls.py                # Core URL patterns
├── ledger/                    # Financial ledger app
│   ├── models.py              # Account, transaction models
│   ├── views.py               # Financial views
│   └── urls.py                # Ledger URL patterns
├── inventory/                 # Inventory management
│   ├── models.py              # Product, stock models
│   ├── views.py               # Inventory views
│   └── urls.py                # Inventory URL patterns
├── payroll/                   # Payroll processing
│   ├── models.py              # Employee, payroll models
│   ├── views.py               # Payroll views
│   └── urls.py                # Payroll URL patterns
├── reports/                   # Financial reporting
│   ├── models.py              # Report models
│   ├── views.py               # Report generation
│   └── urls.py                # Report URL patterns
├── templates/                 # HTML templates
│   ├── base.html              # Base template
│   ├── core/                  # Core templates
│   └── accounts/              # Account templates
├── static/                    # Static files
│   ├── css/                   # Stylesheets
│   └── js/                    # JavaScript files
├── media/                     # User uploaded files
├── requirements.txt           # Python dependencies
├── manage.py                  # Django management script
└── README.md                  # This file
```

## Usage

### Getting Started

1. **Login to the system**
   - Use the superuser credentials you created during setup
   - Or create a new user account through the registration process

2. **Set up your company**
   - Go to Admin → Companies and create your company profile
   - Add company logo and contact information

3. **Configure Chart of Accounts**
   - Navigate to Ledger → Chart of Accounts
   - Create your account structure (Assets, Liabilities, Equity, Income, Expenses)

4. **Add initial data**
   - Create customers and vendors
   - Set up products in inventory
   - Add employees for payroll

5. **Start recording transactions**
   - Use the dashboard to create new transactions
   - Or create journal entries for complex transactions

### Key Workflows

#### Recording a Sale
1. Create a customer (if not exists)
2. Add products to inventory
3. Create a sales transaction
4. System automatically updates inventory and accounts receivable

#### Processing Payroll
1. Add employee information
2. Record time sheets
3. Run payroll calculation
4. Generate payroll reports and checks

#### Generating Reports
1. Navigate to Reports section
2. Select report type and date range
3. Generate report in desired format (PDF, Excel, CSV)
4. Download or email the report

## Configuration

### Database Configuration
For production, update the database settings in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Email Configuration
Configure email settings for notifications:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Security Settings
For production deployment:

```python
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

## API Documentation

The system includes a REST API for integration with other applications:

- **Base URL**: `/api/`
- **Authentication**: Token-based authentication
- **Endpoints**:
  - `/api/accounts/` - Chart of accounts
  - `/api/transactions/` - Financial transactions
  - `/api/products/` - Inventory products
  - `/api/employees/` - Employee data
  - `/api/reports/` - Financial reports

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the GitHub repository
- Email: support@accountingsystem.com
- Documentation: [docs.accountingsystem.com](https://docs.accountingsystem.com)

## Roadmap

### Version 2.0 (Planned)
- [ ] Multi-currency support
- [ ] Advanced reporting with custom dashboards
- [ ] Mobile application
- [ ] Integration with banking APIs
- [ ] Advanced tax calculation engine
- [ ] Workflow automation
- [ ] Advanced security features

### Version 2.1 (Future)
- [ ] AI-powered financial insights
- [ ] Predictive analytics
- [ ] Blockchain integration for audit trails
- [ ] Advanced inventory forecasting
- [ ] Multi-language support

## Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the responsive UI components
- Chart.js for beautiful data visualization
- All contributors and users of this system 