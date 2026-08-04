# 🚀 FastAPI Demo – Products Inventory API

A simple and beginner-friendly REST API built with **FastAPI** for managing product inventory. This project demonstrates the fundamentals of building APIs using FastAPI, including CRUD operations, request validation with Pydantic, and interactive API documentation.

---

## 📌 Features

* Welcome endpoint
* Retrieve all products
* Retrieve a product by its ID
* Create a new product
* Automatic request validation using Pydantic
* Interactive API documentation with Swagger UI and ReDoc
* Lightweight and easy-to-understand project structure

---

## 🛠️ Tech Stack

* **Python 3.x**
* **FastAPI**
* **Pydantic**
* **Uvicorn**

---

## 📁 Project Structure

```text
invoTrack/
│
├── main.py              # FastAPI application and API endpoints
├── models.py            # Pydantic data models
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/navinreddy20/fastapi-demo.git
cd fastapi-demo
```

### 2. Create a virtual environment

#### Windows (PowerShell)

```bash
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

#### Linux / macOS

```bash
python3 -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn
```

or if a requirements file is available:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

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
| ReDoc         | http://127.0.0.1:8000/redoc |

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

## 🧪 Example cURL Commands

### Get All Products

```bash
curl http://localhost:8000/products/
```

### Get Product by ID

```bash
curl http://localhost:8000/products/1
```

### Create Product

```bash
curl -X POST http://localhost:8000/products/ \
-H "Content-Type: application/json" \
-d '{
"id":5,
"name":"Monitor",
"description":"4K Monitor",
"price":299.99,
"quantity":15
}'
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

---

## 📚 Learning Objectives

This project demonstrates:

* Building REST APIs using FastAPI
* API routing
* Path parameters
* Request body validation
* Pydantic models
* Automatic OpenAPI documentation
* Running an ASGI application with Uvicorn

---

## 🚀 Future Improvements

* ✅ Update product endpoint (PUT)
* ✅ Delete product endpoint (DELETE)
* ✅ PostgreSQL integration
* ✅ SQLAlchemy ORM
* ✅ Authentication with JWT
* ✅ Pagination and filtering
* ✅ Docker support
* ✅ Unit testing with Pytest

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository, create a feature branch, and submit a pull request.

---

## 📄 License

This project is intended for learning and educational purposes.

---

## 👨‍💻 Author

Developed as a FastAPI learning project demonstrating REST API development using Python and FastAPI.
