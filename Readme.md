# 🪣 Mundke's Bucket — Product Inventory Manager

> A full-stack CRUD application for managing product inventory with a **FastAPI** backend and **React 18** frontend.

---

## 📐 Architecture Overview

### System Architecture

```mermaid
graph TB
    subgraph Frontend["Frontend — React 18 (localhost:3000)"]
        UI[React SPA]
        AXIOS[Axios HTTP Client]
    end

    subgraph Backend["Backend — FastAPI (localhost:8000)"]
        API[API Endpoints]
        Pydantic[Pydantic Validation]
        SQLA[SQLAlchemy ORM]
    end

    subgraph Database["Database — PostgreSQL"]
        DB[(products_db)]
    end

    UI --> AXIOS
    AXIOS -->|HTTP Requests| API
    API --> Pydantic
    Pydantic --> SQLA
    SQLA --> DB
```

### Data Flow Diagram (Level 0)

```mermaid
flowchart LR
    USER([User / Browser])

    subgraph Client Side
        FORM[Product Form]
        TABLE[Product Table]
        FILTER[Search / Filter]
        SORT[Column Sort]
    end

    subgraph Server Side
        GET_ALL["GET /products"]
        GET_ONE["GET /products/{id}"]
        CREATE["POST /products"]
        UPDATE["PUT /products/{id}"]
        DELETE["DELETE /products/{id}"]
    end

    subgraph Storage
        PSQL[(PostgreSQL<br/>products_db)]
    end

    USER -->|"1. View / Search / Sort"| TABLE
    USER -->|"2. Add / Edit Product"| FORM
    FORM -->|"3. Submit"| CREATE
    FORM -->|"4. Submit Update"| UPDATE
    TABLE -->|"5. Delete Request"| DELETE
    TABLE -->|"6. Fetch All"| GET_ALL
    TABLE -->|"7. Fetch One"| GET_ONE
    GET_ALL -->|"8. Query"| PSQL
    GET_ONE -->|"9. Query"| PSQL
    CREATE -->|"10. Insert"| PSQL
    UPDATE -->|"11. Update"| PSQL
    DELETE -->|"12. Delete"| PSQL
```

### Data Flow Diagram (Level 1 — CRUD Operations)

```mermaid
flowchart TD
    subgraph User_Actions
        A[Open Page]
        B[Add Product]
        C[Edit Product]
        D[Delete Product]
        E[Search / Filter]
        F[Sort Column]
    end

    subgraph Frontend_Handlers
        A1["fetchProducts<br/>GET /products"]
        B1["handleSubmit<br/>POST /products"]
        C1["handleSubmit<br/>PUT /products/{id}"]
        D1["handleDelete<br/>DELETE /products/{id}"]
        E1[useMemo filter]
        F1[sort toggle]
    end

    subgraph Backend_Handlers
        B2["@app.post('/products')<br/>Validate & Insert"]
        C2["@app.put('/products/{id}')<br/>Validate & Update"]
        D2["@app.delete('/products/{id}')<br/>Delete Row"]
    end

    A --> A1
    B --> B1 --> B2
    C --> C1 --> C2
    D --> D1 --> D2
    E --> E1
    F --> F1

    B2 -->|201 Created| B1
    C2 -->|200 OK| C1
    D2 -->|200 OK| D1
```

---

## 🧰 Technology Stack

| Layer | Technology | Version |
|---|---|---|
| **Frontend** | React (Create React App) | 18.x |
| **Backend** | FastAPI (Python) | 3.12 |
| **ORM** | SQLAlchemy | — |
| **Database** | PostgreSQL | — |
| **HTTP Client** | Axios | 1.7.3 |
| **Server** | Uvicorn | — |

---

## 📡 API Reference

Base URL: `http://localhost:8000`

### Health Check

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Health check |

### Products

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/products` | Get all products |
| `GET` | `/products/{id}` | Get a single product by ID |
| `POST` | `/products` | Create a new product |
| `PUT` | `/products/{id}` | Update an existing product |
| `DELETE` | `/products/{id}` | Delete a product |

### Request / Response Schema

**Product Object:**

```json
{
  "id": 1,
  "name": "Widget",
  "description": "A useful widget",
  "price": 19.99,
  "quantity": 100
}
```

### Detailed Endpoints

#### `GET /products`

Returns all products.

**Response `200`:**
```json
[
  { "id": 1, "name": "Widget", "description": "...", "price": 19.99, "quantity": 100 },
  { "id": 2, "name": "Gadget", "description": "...", "price": 29.99, "quantity": 50 }
]
```

#### `GET /products/{id}`

Returns a single product.

**Response `200`:**
```json
{ "id": 1, "name": "Widget", "description": "...", "price": 19.99, "quantity": 100 }
```

**Response `404`:**
```json
{ "detail": "Product not found" }
```

#### `POST /products`

Creates a new product. ID must be unique.

**Response `201`:**
```json
{
  "message": "Product added successfully",
  "product": { "id": 3, "name": "New Item", "description": "...", "price": 9.99, "quantity": 10 }
}
```

**Response `400`:**
```json
{ "detail": "Product ID already exists" }
```

#### `PUT /products/{id}`

Updates an existing product.

**Response `200`:**
```json
{
  "message": "Product updated successfully",
  "product": { "id": 1, "name": "Updated", "description": "...", "price": 24.99, "quantity": 80 }
}
```

**Response `404`:**
```json
{ "detail": "Product not found" }
```

#### `DELETE /products/{id}`

Deletes a product.

**Response `200`:**
```json
{ "message": "Product deleted successfully" }
```

**Response `404`:**
```json
{ "detail": "Product not found" }
```

---

## 🗄️ Database Schema

**Database:** `products_db` (PostgreSQL)

### Table: `products`

| Column | Type | Constraints |
|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY`, `INDEXED` |
| `name` | `VARCHAR` | `INDEXED` |
| `description` | `VARCHAR` | |
| `price` | `FLOAT` | |
| `quantity` | `INTEGER` | |

Auto-created on application startup via `Base.metadata.create_all(bind=engine)`.

---

## 📁 Project Structure

```
fastapi-demo-products-with-ui/
│
├── Readme.md
│
├── backend/
│   ├── main.py                  # FastAPI app — all routes & CORS config
│   ├── database_config.py       # SQLAlchemy engine & session
│   ├── models/
│   │   ├── Products.py          # Pydantic request/response schema
│   │   └── database_models.py   # SQLAlchemy ORM model
│   └── demoenv/                 # Python virtual environment
│
├── frontend/
│   ├── package.json             # npm config (proxy: localhost:8000)
│   ├── public/
│   │   └── index.html           # HTML entry
│   └── src/
│       ├── index.js             # React entry point
│       ├── index.css            # Global styles
│       ├── App.js               # Main component — CRUD, filter, sort
│       ├── App.css              # Application styles
│       ├── TaglineSection.js    # Branding component
│       └── TaglineSection.css   # Tagline styles
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- Node.js 18+
- PostgreSQL running on `localhost:5432`

### 1. Clone & Navigate

```bash
cd fastapi-demo-products-with-ui
```

### 2. Backend Setup

```bash
cd backend

# Activate virtual environment
.\demoenv\Scripts\activate

# Install dependencies (if starting fresh)
pip install fastapi uvicorn sqlalchemy psycopg2

# Run the server
uvicorn main:app --reload
```

Backend runs at `http://localhost:8000`.

### 3. Database Setup

Ensure PostgreSQL is running with:
- **Host:** `localhost:5432`
- **User:** `postgres`
- **Password:** `Mundke@22`
- **Database:** `products_db`

The `products` table is auto-created on first run.

### 4. Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at `http://localhost:3000` and proxies API calls to `localhost:8000`.

---

## ✨ Features

- **Create** — Add new products with name, description, price, and quantity
- **Read** — View all products in a responsive table
- **Update** — Edit existing products inline via a reusable form
- **Delete** — Remove products with a confirmation prompt
- **Search** — Client-side real-time filtering by ID, name, or description
- **Sort** — Click column headers to sort ascending / descending (with visual indicators)
- **Responsive** — Adapts to desktop, tablet, and mobile layouts
- **Toast Notifications** — Auto-dismissing success / error messages

---

## 🛠️ Development Notes

- **CORS:** Wide open (`allow_origins=["*"]`) for local development only.
- **No authentication** — This is a demo application.
- **Frontend proxy** — `package.json` includes `"proxy": "http://localhost:8000"` for development convenience.

---

## 📄 License

MIT
