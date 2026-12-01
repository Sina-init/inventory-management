# Inventory Management System

A console-based Inventory and Sales Management System built with Python and SQL Server.
The project allows users to manage products, customers, categories, and orders while keeping track of product stock and sales data.

## Features

- Product management
  - Show products
  - Add products
  - Edit products
  - Delete products
  - Search products

- Customer management
  - Show customers
  - Add customers
  - Edit customers
  - Delete customers
  - Search customers

- Category management
  - Show categories
  - Add categories
  - Edit categories
  - Delete categories
  - Search categories

- Order management
  - Show orders
  - Add orders
  - Edit orders
  - Track order items
  - Calculate order totals
  - Update product stock automatically

## Technologies

- Python
- SQL Server
- pyodbc

## Database

The project uses a relational SQL Server database with the following tables:

- `Products`
- `Customers`
- `Categories`
- `Orders`
- `OrderItems`

The database uses primary keys and foreign keys to maintain relationships between the tables.

## Project Structure

```text
InventoryManagement/
│
├── main.py
├── database.py
├── README.md
└── .gitignore
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sina-init/inventory-management
```

### 2. Install the required Python package

```bash
pip install pyodbc
```

### 3. Configure the database

Create the `InventoryManagement` database in SQL Server and make sure the required tables and relationships are created.

Then update the connection settings in `database.py` if necessary.

### 4. Run the application

```bash
python main.py
```

## Notes

This project is a console-based application created for learning and practicing Python, SQL Server, database relationships, CRUD operations, and Python database integration.
