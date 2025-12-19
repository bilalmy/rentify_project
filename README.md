<<<<<<< HEAD
🏠 RentiFy

A modern rental property management system built with Django that allows property owners to list their properties for rent, while tenants can browse, filter, book, and securely pay online. The platform streamlines the entire rental workflow—from property posting to booking confirmation and payment processing.

⭐ Features

Property Listings: Owners can add, edit, delete and manage their properties

Advanced Search: Tenants can search properties by type, price, and location

Booking System: Tenants can request/book a property online

Stripe Payments: Secure payment processing for property bookings

User Authentication: Role-based login for Owners & Tenants

Owner Dashboard: Manage properties and view bookings/payments and can update their profile

Tenant Dashboard: View booked properties and payment history and can update their profile

Responsive UI: Clean and mobile-friendly front-end with Django templates

🛠 Tech Stack

Backend: Django 4.x / 5.x

Database: SQLite (Development) 

Authentication: Django built-in auth system + proper email verifcation ( realtime )

Payments: Stripe Checkout Integration

Frontend: HTML, CSS, Bootstrap, Django Templates

📦 Prerequisites

Python 3.8+

pip (Package Manager)

Virtual Environment (Recommended)

Stripe Account (for payment integration)

🚀 Installation
1. Clone the repository
git clone https://github.com/bilalalam/rentify.git
cd rentify

2. Create & activate virtual environment
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Set up environment variables

Create a .env file:

SECRET_KEY=your-secret-key
DEBUG=True
STRIPE_PUBLIC_KEY=your-stripe-public-key
STRIPE_SECRET_KEY=your-stripe-secret-key
STRIPE_SUCCESS_URL=http://localhost:8000/payments/success/
STRIPE_CANCEL_URL=http://localhost:8000/payments/cancel/

5. Run migrations
python manage.py makemigrations
python manage.py migrate

6. Create superuser
python manage.py createsuperuser

7. Start development server
python manage.py runserver


Visit:
👉 http://127.0.0.1:8000


📁 Folder Structure
RentifyProject/
│
├── config/                   
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│    └── media/
│
├                       
└── rentifyapp/               
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── forms.py
│       ├── models.py
│       ├── urls.py
│       ├── utils.py
│       ├── views.py
│       ├── utils.py
│       ├── templates/
│       │   ├── authentication/
│       │   ├── property/
│       │   ├── payment/
│       │   └── role/
│       │
│       └── static/
│           ├── css/
│           │   ├── signup.css
│           │   └── property_details.css
│       
│       
│
├── media/
          ├──profile
          ├──property_images
│
├── db.sqlite3
├── manage.py
└── README.md


🔑 Key Functionality
🔐 Authentication

User registration

Login & logout

Role-based access:

Owner → Can add/manage properties

Tenant → Can book & pay

Profile management

🏡 Property Management

Add, update, delete a property

Upload property images

Set rent price, description, and type

Search & filter properties

View property details

💳 Stripe Payments

Secure online payments

Stripe-hosted checkout session

Payment success & cancellation pages

Stores booking/payment history

📊 Dashboards
Owner Dashboard

View all listed properties

Manage bookings

Track payments

Tenant Dashboard

See booked properties

Payment history

🧪 Testing

Run tests (if any):

python manage.py test

⚙️ Environment Variables (Production)

SECRET_KEY

DEBUG=False

ALLOWED_HOSTS

STRIPE_PUBLIC_KEY

STRIPE_SECRET_KEY
=======
# rentify_project
rentify_project that serves to customer who wants to make more community for rent their properties
>>>>>>> cf1e6931da1552798c1f2e93400a654e305ddd86
