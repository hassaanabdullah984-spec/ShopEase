# ShopEase – E-Commerce Shopping System

ShopEase is a web-based e-commerce shopping system developed using Django and MongoDB.

## Technologies Used
- Python
- Django
- MongoDB
- PyMongo
- HTML
- CSS
- JavaScript
- Bootstrap (if used)

## Features
- Customer registration and login
- Product catalogue
- Product details
- Shopping cart
- Checkout system
- Order management
- Admin dashboard
- Product management
- MongoDB database integration

## Project Structure

- `config/` – Django project configuration
- `shop/` – Main application
- `shop/templates/` – HTML templates
- `shop/static/` – CSS and JavaScript
- `manage.py` – Django management utility

## Local Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required packages.
4. Configure your `.env` file.
5. Start MongoDB.
6. Run Django migrations.
7. Start the development server.

## Environment Variables

Create a `.env` file containing:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
MONGODB_URI=mongodb://localhost:27017/
DB_NAME=ShopEaseDB
```

## Run the Project

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Developer

Hassaan Abdullah
