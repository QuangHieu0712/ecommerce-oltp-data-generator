
# E-commerce OLTP Data Generator

## 1. Project Overview

This project focuses on designing a relational database for an e-commerce system and generating synthetic data using **Python**, **Faker**, and **PostgreSQL**.

The main objectives are:

- Design a relational database for an e-commerce system.
- Generate realistic synthetic data using Faker.
- Maintain data integrity using primary and foreign keys.
- Manage database connections using Python.
- Validate generated data using SQL queries.

---

## 2. Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.12** | Data generation |
| **PostgreSQL** | Relational database |
| **Faker** | Synthetic data generation |
| **psycopg2** | PostgreSQL connection |
| **python-dotenv** | Environment variable management |
| **SQL** | Database operations and data validation |
| **Git & GitHub** | Version control |

---

## 3. Database Design

The database consists of **9 tables**.

| Table | Description | Records |
|---|---|---:|
| `brand` | Product brands | 20 |
| `category` | Parent and child categories | 25 |
| `seller` | Seller information | 50 |
| `customer` | Customer information | 30,000 |
| `product` | Product information | 3,000 |
| `promotion` | Promotion information | 30 |
| `promotion_product` | Product-promotion relationships | 500 |
| `orders` | Customer orders | Not generated |
| `order_items` | Order details | Not generated |

**Note:** Data generation for orders and order items is outside the scope of this project.

### Audit Columns

Each table includes audit columns to track data changes:

- `created_at`
- `created_by`
- `updated_at`
- `updated_by`
- `is_deleted`
- `deleted_at`
- `deleted_by`

These columns help track record creation, updates, and logical deletion.

---

## 4. Project Structure

```text
ecommerce-oltp-data-generator/
├── config/
│   ├── __init__.py
│   └── config.py
├── database/
│   ├── __init__.py
│   └── connect.py
├── data_generation/
│   ├── __init__.py
│   ├── generate_brand.py
│   ├── generate_category.py
│   ├── generate_seller.py
│   ├── generate_customer.py
│   ├── generate_product.py
│   ├── generate_promotion.py
│   └── generate_promotion_product.py
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

---

## 5. Data Generation Workflow

```mermaid
flowchart TD
    A[Start] --> B[Connect to PostgreSQL]
    B --> C[Generate Brands]
    C --> D[Generate Categories]
    D --> E[Generate Sellers]
    E --> F[Generate Customers]
    F --> G[Generate Products]
    G --> H[Generate Promotions]
    H --> I[Generate Promotion Products]
    I --> J[Data Validation]
```

Data is generated in a specific order to maintain **foreign key relationships** between tables.

---

## 6. Installation and Configuration

### Prerequisites

- Python 3.12
- PostgreSQL
- Git
- An existing e-commerce database schema

### Step 1: Clone the Repository

```bash
git clone https://github.com/QuangHieu0712/ecommerce-oltp-data-generator.git
cd ecommerce-oltp-data-generator
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment using Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file from `.env.example`:

```bash
cp .env.example .env
```

Update the database configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce
DB_USER=postgres
DB_PASSWORD=your_password
```

**Note:** The actual `.env` file is excluded from Git to protect database credentials.

### Step 5: Prepare the Database

Create the PostgreSQL database and the required tables before running the data generation scripts.

The SQL schema is managed separately and is not included in the current repository.

---

## 7. Running the Project

### Test Database Connection

```bash
python -m database.connect
```

Expected output:

```text
PostgreSQL connection successful!
Database connection closed.
```

### Generate Synthetic Data

```bash
python main.py
```

The program executes the data generation modules in sequence.

**Warning:** Running the program multiple times on an existing populated database may cause duplicate records or constraint violations. Use an empty, prepared database for a new generation run.

---

## 8. Data Validation

SQL queries are used to verify the number of generated records.

Example:

```sql
SELECT COUNT(*) FROM customer;

SELECT COUNT(*) FROM product;

SELECT COUNT(*) FROM brand;

SELECT COUNT(*) FROM category;
```

### Project Results

| Metric | Result |
|---|---:|
| Tables with generated data | **7** |
| Customers | **30,000** |
| Products | **3,000** |
| Sellers | **50** |
| Brands | **20** |
| Categories | **25** |
| Promotions | **30** |
| Promotion-product relationships | **500** |
| Total generated records | **33,625** |

---

## 9. Learning Outcomes

Through this project, I gained hands-on experience in:

- Relational database design.
- Primary keys and foreign keys.
- Synthetic data generation using Faker.
- PostgreSQL database connections.
- Data insertion using Python.
- SQL queries and data validation.
- Audit columns and logical deletion.
- Python project organization.
- Database configuration using environment variables.

---

## 10. Future Improvements

- Generate data for orders and order items.
- Include SQL scripts for database creation.
- Improve data validation.
- Optimize data generation and insertion.

---

## 11. Author

**Le Ngo Quang Hieu**

Aspiring Data Engineer

**GitHub:** [QuangHieu0712](https://github.com/QuangHieu0712)
