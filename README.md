# 💰 Expense Tracker

A full-stack web application for tracking personal income and expenses. The application enables users to manage financial transactions, monitor spending habits, and maintain an organized record of their finances through a secure and intuitive interface.

---

## Overview

Expense Tracker is designed to simplify personal financial management by providing a centralized platform for recording, categorizing, and analyzing transactions. The application supports secure user authentication, complete transaction management, and a dashboard that provides meaningful financial insights.

---
## 📌 Features

* Welcome endpoint
* Retrieve all products
* Retrieve a product by its ID
* Create a new product
* Automatic request validation using Pydantic
* Interactive API documentation with Swagger UI 
* Lightweight and easy-to-understand project structure

---

## 🛠️ Tech Stack

* **Python 3.x**
* **FastAPI**
* **Pydantic**
* **Uvicorn**

---

## 📁 Project Structure

```text id="jx1u4g"
expense-tracker/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── database_models.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── README.md
└── .gitignore
``

---

## ⚙️▶️ Run the Application

```bash
uvicorn main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI automatically generates API documentation.

| Documentation | URL                         |
| ------------- | --------------------------- |
| Swagger UI    | http://127.0.0.1:8000/docs  |

---

## 📌 Available Endpoints

| Method | Endpoint                 | Description                 |
| ------ | ------------------------ | --------------------------- |
| GET    | `/`                      | Welcome message             |
| GET    | `/products/`             | Retrieve all products       |
| GET    | `/products/{product_id}` | Retrieve a specific product |
| POST   | `/products/`             | Create a new product        |

---

## 📥 Request Example

### Create Product

**POST** `/products/`

```json
{
  "id": 5,
  "name": "Monitor",
  "description": "4K Monitor",
  "price": 299.99,
  "quantity": 15
}
```

---

## 📤 Response Example

```json
{
  "id": 5,
  "name": "Monitor",
  "description": "4K Monitor",
  "price": 299.99,
  "quantity": 15
}
```


---

## 📦 Product Model

| Field       | Type    | Description               |
| ----------- | ------- | ------------------------- |
| id          | Integer | Unique product identifier |
| name        | String  | Product name              |
| description | String  | Product description       |
| price       | Float   | Product price             |
| quantity    | Integer | Available stock quantity  |


## 🚀 Future Improvements

* ✅ Authentication with JWT
* ✅ Pagination and filtering
* ✅ Docker support
* ✅ Unit testing with Pytest

---

## 👨‍💻 Author

Developed as a FastAPI learning project demonstrating REST API development using Python and FastAPI.
