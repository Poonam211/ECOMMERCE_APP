# E-Commerce Web Application

A simple **E-Commerce Web Application** built using **Flask** with **Excel-based storage** (`data_new.xlsx`).  
This app allows users to **register, login, manage products, and place orders**. It supports three user roles: **Admin, Seller, and Customer**.

---

## Features

### Authentication
- User registration and login.
- Session management.
- Supports **Admin, Seller, and Customer** roles.

### Customer Management
- Admin can view, add, edit, and delete customers.
- Data stored in the `Customers` sheet of Excel.

### Product Management
- Sellers and Admins can add, edit, and delete products.
- Customers can view products and buy them.
- Product inventory is tracked using the `Stock` column.

### Orders
- Customers can place orders and specify quantity.
- Order history is saved in the `Orders` sheet.
- Admin can edit or delete any order.

### User Management (Admin only)
- Admin can view all registered users.
- Admin can edit or delete user accounts.

## Project Structure

ECOMMERCE_APP/
├── app.py # Flask application entry point
├── data_new.xlsx # Excel file storing Users, Customers, Products, Orders
├── routes/
│ ├── auth/
│ │ ├── auth.py
│ │ └── templates/auth/
│ │ ├── login.html
│ │ └── register.html
│ ├── customers/
│ │ ├── customers.py
│ │ └── templates/customers/
│ │ ├── customer_list.html
│ │ └── edit_customer.html
│ ├── products/
│ │ ├── products.py
│ │ └── templates/products/
│ │ ├── product_list.html
│ │ ├── add_product.html
│ │ └── edit_product.html
│ └── orders/
│ ├── orders.py
│ └── templates/orders/
│ ├── order_history.html
│ ├── buy_product.html
│ ├── order_success.html  # Success page after placing an order
│ └── edit_order.html
├── templates/
│ └── base.html # Main layout
├── LICENSE
└── README.md


