# Project Report Summary: ShopWithMe E-commerce Platform

## 1. Project Overview
**ShopWithMe** is a robust, multi-role e-commerce web application designed to provide a seamless shopping experience for customers and efficient management tools for administrators. Built using the **Python Flask** framework, it leverages **SQLite** for data persistence and features a modern, responsive frontend styled with **Materialize CSS** (Material Design).

## 2. Objectives
The primary objective was to develop a functional e-commerce platform that supports:
*   Secure user authentication and role-based access control.
*   Comprehensive product and inventory management for admins.
*   Intuitive product browsing, cart management, and checkout processes for customers.
*   A visually appealing, professional user interface using Material Design principles.

## 3. Technology Stack
*   **Backend**: Python, Flask (Web Framework).
*   **Database**: SQLite (Relational Database), SQLAlchemy (ORM).
*   **Frontend**: HTML5, Jinja2 Templating, Materialize CSS (UI Framework), JavaScript.
*   **Authentication**: Flask-Login, Werkzeug Security.

## 4. Key Features

### 4.1 User Roles & Authentication
*   **Secure Sign-up/Login**: Implemented robust validation for unique emails/phone numbers and strong password enforcement.
*   **Role-Based Access**: Distinct dashboards and permissions for **Customers** and **Administrators**.

### 4.2 Customer Features
*   **Product Browsing**: Dynamic product grid with image support and details.
*   **Shopping Cart**: Full-featured cart with functionality to add items, adjust quantities (with stock limit enforcement), and remove items.
*   **Wishlist**: Ability to save products for later.
*   **Checkout**: Streamlined checkout process with address entry and order confirmation.

### 4.3 Admin Features
*   **Dashboard**: Overview of products and quick actions.
*   **Product Management (CRUD)**: Create, Read, Update, and Delete products with support for multiple images, pricing, and discounts.
*   **Inventory Control**: Real-time stock management to prevent overselling.
*   **Sales Review**: Interface to view and track customer orders.

## 5. Conclusion
The **ShopWithMe** project successfully demonstrates the implementation of a full-stack web application. It meets all functional requirements, offering a secure, user-friendly environment for online commerce while providing powerful tools for business administration. The use of Flask and Materialize CSS ensures the application is both lightweight and aesthetically modern.
