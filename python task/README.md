# 🚀 Flask User Management REST API

## 📘 Objective
A simple REST API built using **Flask** that performs CRUD operations (Create, Read, Update, Delete) on user data stored in an in‑memory dictionary.

---

## 📦 Features
- GET all users  
- GET a user by ID  
- POST new user  
- PUT update existing user  
- DELETE a user  
- Home route (`/`) to verify server status  
- JSON responses for all operations  

---

## 🛠 Tools Used
- **Python 3**
- **Flask**
- **Postman / cURL** for testing

---

## ▶️ How to Run the Project

### 1️⃣ Install Flask
```bash
pip install flask
```

### 2️⃣ Run the Application
```bash
python app.py
```

Server runs at:
```
http://127.0.0.1:5000/
```

---

## 🧪 API Endpoints

### ✔ Home Route
```
GET /
```
Response:
```
"🚀 Flask User API is running!"
```

---

### ✔ Get All Users
```
GET /users
```

### ✔ Get User by ID
```
GET /users/<id>
```

---

### ✔ Add New User
```
POST /users
```
**Body (JSON):**
```json
{
  "name": "Abhilash",
  "email": "abhilash@gmail.com"
}
```

---

### ✔ Update User
```
PUT /users/<id>
```
**Body (JSON):**
```json
{
  "name": "Updated Name"
}
```

---

### ✔ Delete User
```
DELETE /users/<id>
```

---

## 📌 Folder Structure
```
Flask-API/
│── app.py
└── README.md
```

---

## 👨‍💻 Author
**Chennuri Abhilash**  
Python Developer Intern @ Elevate Labs
