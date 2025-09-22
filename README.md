# FastAPI MySQL Search API

A simple FastAPI backend connected to a MySQL database that supports **search and filtering** of products based on query, category, and price. This project is ideal for demonstrating building a **filterable API with database integration**.

---

## Features

- Search products by keyword (`query`)
- Filter products by `category`, `min_price`, and `max_price`
- Dynamic query construction using SQLAlchemy ORM
- MySQL database integration
- Easy configuration via `.env` file

---

## Requirements

- Python 3.10+
- MySQL 8+
- Virtual environment (recommended)

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/your-repo.git
cd your-repo
```

2. **Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate      # Linux/WSL
venv\Scripts\activate         # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Setup MySQL database**

```bash
CREATE DATABASE shopdb;
USE shopdb;

CREATE TABLE products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  category VARCHAR(50) NOT NULL,
  price DECIMAL(10,2) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
Insert dummy data as well.


5. **Configure environment variables**

```bash
Create a .env file in the project root:

DB_USERNAME=myuser
DB_PASSWORD=mypassword
DB_HOST=localhost
DB_PORT=3306
DB_NAME=shopdb
```


6. **Run FastAPI server**

```bash
uvicorn main:app --reload
```


# API Usage

## Endpoint: /search

### Query Parameters:

- query (optional) – search keyword

- category (optional) – product category

- min_price (optional) – minimum price filter

- max_price (optional) – maximum price filter

Example:

```bash
GET /search?query=laptop&category=electronics&min_price=500&max_price=1500
```

Response:
```bash
{
  "count": 2,
  "results": [
    {
      "id": 1,
      "name": "Laptop Pro 15",
      "category": "electronics",
      "price": 1200.0,
      "created_at": "2025-09-23T21:00:00"
    },
    {
      "id": 2,
      "name": "Gaming Laptop X",
      "category": "electronics",
      "price": 950.0,
      "created_at": "2025-09-23T21:01:00"
    }
  ]
}
```
