# Shopora

<p align="center">
  <strong>A Modern Multi-Vendor E-Commerce Marketplace</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Django-5.1-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PostgreSQL-Neon-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Tailwind-CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind">
</p>

<p align="center">
  Shopora is a full-featured multi-vendor e-commerce platform that enables multiple sellers to list and sell products while providing customers with a seamless shopping experience.
</p>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage Guide](#usage-guide)
- [Database Models](#database-models)
- [URL Patterns](#url-patterns)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Overview

Shopora is a production-ready multi-vendor marketplace built with Django. It provides a complete solution for businesses looking to launch their own Amazon/Flipkart-style marketplace with vendor management, product catalogs, order processing, and customer features.

### Key Highlights

- **Multi-Vendor Architecture**: Multiple vendors can sell on a single platform
- **Complete E-Commerce Flow**: From browsing to checkout to order tracking
- **Vendor Dashboard**: Full control for vendors to manage products and orders
- **Modern UI**: Clean, responsive design with Tailwind CSS
- **Scalable**: Built with PostgreSQL for production workloads

---

## Features

### Customer Features

| Feature | Description |
|---------|-------------|
| **User Authentication** | Secure registration and login system |
| **Product Browsing** | Browse products by category with filtering |
| **Search** | Full-text search across products, vendors, and categories |
| **Product Variants** | Select size, color, and other attributes |
| **Shopping Cart** | Add, update, and remove items |
| **Checkout** | Complete checkout with shipping details |
| **Order Tracking** | Visual timeline for order status |
| **Wishlist** | Save products for later |
| **Reviews & Ratings** | Rate and review purchased products |
| **Vendor Stores** | Visit individual vendor store pages |

### Vendor Features

| Feature | Description |
|---------|-------------|
| **Vendor Registration** | Apply to become a vendor |
| **Approval System** | Admin approval workflow |
| **Dashboard** | Overview of sales, orders, and products |
| **Product Management** | Add, edit, delete products |
| **Variant Management** | Manage size, color, stock, SKU |
| **Order Management** | View and update order status |
| **Store Settings** | Edit store information, logo, banner |

### Admin Features

| Feature | Description |
|---------|-------------|
| **Vendor Approval** | Approve or reject vendor applications |
| **Category Management** | Create and manage product categories |
| **Order Monitoring** | View all platform orders |
| **User Management** | Manage customers and vendors |

---

## Tech Stack

### Backend
- **Django 5.1** - Web framework
- **PostgreSQL** - Primary database (Neon serverless)
- **Python 3.10+** - Programming language

### Frontend
- **Tailwind CSS** - Utility-first CSS framework
- **Vanilla JavaScript** - Interactive components
- **Responsive Design** - Mobile-first approach

### Infrastructure
- **Neon** - Serverless PostgreSQL
- **python-dotenv** - Environment variable management

---

## Project Structure

```
shopora/
│
├── apps/                      # Django applications
│   ├── accounts/              # User authentication & profiles
│   │   ├── models.py          # Custom User model
│   │   ├── views.py           # Login, Register, Logout
│   │   ├── forms.py           # Authentication forms
│   │   └── urls.py
│   │
│   ├── vendors/               # Vendor management
│   │   ├── models.py          # Vendor model
│   │   ├── views.py           # Dashboard, Products, Orders
│   │   ├── forms.py           # Vendor registration form
│   │   └── urls.py
│   │
│   ├── products/              # Product catalog
│   │   ├── models.py          # Product, Category, Variant, Review
│   │   ├── views.py           # Listing, Detail, Search, Wishlist
│   │   ├── forms.py           # Product & Review forms
│   │   └── urls.py
│   │
│   ├── cart/                  # Shopping cart
│   │   ├── models.py          # Cart, CartItem
│   │   ├── views.py           # Add, Update, Remove
│   │   ├── context_processors.py
│   │   └── urls.py
│   │
│   ├── orders/                # Order management
│   │   ├── models.py          # Order, OrderItem, StatusHistory
│   │   ├── views.py           # Checkout, My Orders, Tracking
│   │   └── urls.py
│   │
│   └── core/                  # Core functionality
│       └── views.py           # Home page
│
├── config/                    # Project configuration
│   ├── settings.py            # Django settings
│   ├── urls.py                # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── templates/                 # HTML templates
│   ├── base/
│   │   └── base.html          # Base template with navbar & footer
│   ├── accounts/              # Auth templates
│   ├── products/              # Product templates
│   ├── cart/                  # Cart templates
│   ├── orders/                # Order templates
│   ├── vendors/               # Vendor templates
│   └── home.html              # Homepage
│
├── static/                    # Static files
│   ├── css/
│   ├── js/
│   └── images/
│
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in git)
└── README.md
```

---

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- PostgreSQL database or [Neon](https://neon.tech) account
- Git

### Step-by-Step Setup

#### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/shopora.git
cd shopora
```

#### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv env

# Activate virtual environment
# On Windows:
env\Scripts\activate

# On macOS/Linux:
source env/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-super-secret-key-change-this-in-production
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (Neon PostgreSQL)
DATABASE_URL=postgresql://username:password@ep-xxxx.neon.tech/neondb?sslmode=require
```

#### 5. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### 6. Create Superuser

```bash
python manage.py createsuperuser
```

#### 7. Run Development Server

```bash
python manage.py runserver
```

#### 8. Access the Application

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Homepage |
| http://127.0.0.1:8000/admin/ | Admin Panel |
| http://127.0.0.1:8000/accounts/login/ | Login |
| http://127.0.0.1:8000/accounts/register/ | Register |
| http://127.0.0.1:8000/products/ | Product Listing |
| http://127.0.0.1:8000/vendor/dashboard/ | Vendor Dashboard |

---

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `DEBUG` | Yes | Enable/disable debug mode |
| `SECRET_KEY` | Yes | Django secret key for security |
| `ALLOWED_HOSTS` | Yes | Comma-separated list of allowed hosts |
| `DATABASE_URL` | Yes | PostgreSQL connection string |

### Database Setup (Neon)

1. Create a free account at [neon.tech](https://neon.tech)
2. Create a new project
3. Copy the connection string
4. Add it to your `.env` file as `DATABASE_URL`

---

## Usage Guide

### Customer Journey

```
Register → Browse Products → Select Variant → Add to Cart → Checkout → Track Order
```

1. **Registration**: Create an account with email and password
2. **Browse**: Explore products by category or search
3. **Product Detail**: View details, select size/color, read reviews
4. **Cart**: Add items, update quantities
5. **Checkout**: Enter shipping address, place order
6. **Tracking**: Monitor order status via timeline

### Vendor Journey

```
Register → Become Vendor → Wait for Approval → Add Products → Manage Orders
```

1. **Apply**: Submit vendor application with store details
2. **Approval**: Admin reviews and approves application
3. **Dashboard**: Access vendor dashboard
4. **Products**: Add products with variants and pricing
5. **Orders**: View orders and update status

### Admin Tasks

1. **Approve Vendors**: Review pending vendor applications
2. **Manage Categories**: Create product categories
3. **Monitor Platform**: View all orders and users

---

## Database Models

### User Model
```
User
├── username
├── email
├── phone
├── is_vendor
├── is_customer
└── avatar
```

### Vendor Model
```
Vendor
├── user (OneToOne)
├── store_name
├── slug
├── description
├── logo (URL)
├── banner (URL)
├── status (pending/approved/rejected)
├── commission_rate
└── contact details
```

### Product Model
```
Product
├── vendor (ForeignKey)
├── category (ForeignKey)
├── name
├── slug
├── description
├── price
├── compare_price
├── thumbnail (URL)
├── status
└── is_featured
```

### ProductVariant Model
```
ProductVariant
├── product (ForeignKey)
├── attributes (JSON: size, color)
├── sku
├── price
├── stock
└── image (URL)
```

### Order Model
```
Order
├── user (ForeignKey)
├── order_number
├── status
├── payment_status
├── subtotal
├── total
└── shipping details
```

---

## URL Patterns

### Public URLs

| URL | View | Description |
|-----|------|-------------|
| `/` | home | Homepage |
| `/products/` | product_list | Product listing |
| `/products/<slug>/` | product_detail | Product detail |
| `/products/search/` | search | Search results |
| `/vendor/store/<slug>/` | vendor_store | Vendor store page |

### Authentication URLs

| URL | View | Description |
|-----|------|-------------|
| `/accounts/register/` | register | User registration |
| `/accounts/login/` | login | User login |
| `/accounts/logout/` | logout | User logout |

### Customer URLs (Login Required)

| URL | View | Description |
|-----|------|-------------|
| `/cart/` | cart | Shopping cart |
| `/orders/checkout/` | checkout | Checkout page |
| `/orders/my-orders/` | my_orders | Order history |
| `/products/wishlist/` | wishlist | Wishlist |

### Vendor URLs (Vendor Required)

| URL | View | Description |
|-----|------|-------------|
| `/vendor/dashboard/` | vendor_dashboard | Vendor dashboard |
| `/vendor/products/` | vendor_products | Product management |
| `/vendor/orders/` | vendor_orders | Order management |
| `/vendor/settings/` | store_settings | Store settings |

---

## Deployment

### Production Checklist

- [ ] Set `DEBUG=False`
- [ ] Generate new `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up static files (`collectstatic`)
- [ ] Configure production database
- [ ] Set up HTTPS
- [ ] Configure email backend

### Deploy to Railway/Render

1. Push code to GitHub
2. Connect repository to Railway/Render
3. Add environment variables
4. Deploy

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add comments for complex logic
- Write docstrings for functions

---

## License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 Shopora

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## Author

**Your Name**

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## Acknowledgments

- [Django](https://www.djangoproject.com/) - The web framework
- [Tailwind CSS](https://tailwindcss.com/) - CSS framework
- [Neon](https://neon.tech/) - Serverless PostgreSQL
- [Unsplash](https://unsplash.com/) - Stock images

---

<p align="center">
  <strong>Built with Django</strong>
</p>
