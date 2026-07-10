# 🛒 ShopSphere

ShopSphere is a full-stack E-Commerce web application developed using **Django** and **Bootstrap 5**. It provides a modern online shopping experience with secure user authentication, product browsing, shopping cart, wishlist, checkout, order management, and user profile management.

The project focuses on implementing real-world e-commerce functionalities while following clean UI design and scalable backend architecture.

---

# 📌 Features

## 👤 User Authentication
- User Registration
- Secure User Login
- Secure Logout
- User Profile Management
- Profile Picture Upload
- Gender Selection
- Address Management

---

## 🛍 Product Management
- Product Categories
- Product Listing
- Product Details Page
- Product Images
- Product Search
- Product Availability
- Stock Management

---

## ❤️ Wishlist
- Add Products to Wishlist
- Remove Products from Wishlist
- Wishlist Counter
- User-specific Wishlist

---

## 🛒 Shopping Cart
- Add Products to Cart
- Update Product Quantity
- Remove Products from Cart
- Cart Total Calculation
- Stock Validation
- Session-based Cart Management

---

## 📦 Checkout
- Professional Checkout Interface
- Delivery Address Confirmation
- Edit Saved Address
- Order Summary
- Estimated Delivery Information
- Secure Checkout Workflow

---

## 💳 Payment

### Current Implementation
- Cash on Delivery (COD)

### Upcoming Payment Options
- Razorpay Integration
- UPI Payments
- Credit/Debit Cards
- Net Banking

---

## 📋 Order Management
- Place Orders
- My Orders Page
- Order Summary
- Automatic Stock Reduction
- Automatic Cart Clearance After Order
- Order Status Management

---

# 🛠 Tech Stack

## Backend
- Python
- Django

## Frontend
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons

## Database
- SQLite3

---

# 📂 Project Structure

```
ShopSphere/
│
├── accounts/
├── cart/
├── orders/
├── products/
├── templates/
├── static/
├── media/
├── config/
├── manage.py
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ShopSphere.git
```

## Move into the Project Directory

```bash
cd ShopSphere
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Apply Database Migrations

```bash
python manage.py migrate
```

## Run Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

# 📸 Screenshots

The following application pages can be included as screenshots:

- Home Page
- Product Listing
- Product Details
- Shopping Cart
- Wishlist
- Checkout
- Payment
- My Orders
- User Profile

---

# 🚀 Planned Enhancements

- Razorpay Payment Gateway
- UPI Payments
- OTP Verification During Registration
- Email Notifications
- Order Tracking
- Product Reviews & Ratings
- Coupons & Discount System
- Admin Dashboard Enhancements
- AI-based Product Recommendations

---

# 🎯 Learning Outcomes

This project helped in gaining practical experience with:

- Django Framework
- Django Authentication
- Session Management
- CRUD Operations
- Bootstrap UI Design
- Database Relationships
- Order Processing Workflow
- User Profile Management
- Git & GitHub Version Control

---

# 📄 License

This project was developed as part of a **Full Stack Development Internship** for learning and demonstration purposes.