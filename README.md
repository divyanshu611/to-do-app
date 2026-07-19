# 🐍 Todo REST API — Multi-Stage Docker Demo

## 📌 What Does This Project Teach?

This project demonstrates how to use **multi-stage Docker builds** to create a **production-ready container image** that includes only the essential components required to run the application.

---

## 📁 Project Files

| File               | Description                                       |
| ------------------ | ------------------------------------------------- |
| `app.py`           | Flask-based Todo API with full CRUD functionality |
| `requirements.txt` | List of Python dependencies                       |
| `Dockerfile`       | ⭐ Implements the multi-stage Docker build         |

---

## 🐳 Docker Commands

### Step 1 — Build the Image

```bash
docker build -t todo-api .
```

### Step 2 — Run the Container

```bash
docker run -p 5000:5000 todo-api
```

### Step 3 — Check Image Size

```bash
docker images
```

---

## 🧪 Test the API (Using curl)

```bash
# Get all todos
curl http://localhost:5000/todos

# Create a new todo
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Docker"}'

# Mark todo as complete (id=1)
curl -X PUT http://localhost:5000/todos/1

# Delete a todo (id=1)
curl -X DELETE http://localhost:5000/todos/1
```

---

## 🏗️ Why Use Multi-Stage Builds?

```
Stage 1 (Builder)          Stage 2 (Runner)
─────────────────          ────────────────
python:3.11                python:3.11-slim
~1 GB                      ~60 MB
Install dependencies       Copy only virtual environment
Includes build tools       No pip or build tools
```

---

## ✅ Key Benefits

1. **Smaller Image Size**
   Faster deployments and reduced storage usage.

2. **Improved Security**
   No unnecessary tools or packages in the final image.

3. **Cleaner Production Environment**
   Only application code and required dependencies are included.

---

## 🎓 Discussion Points

1. Why do we use `AS builder` and `AS runner` in a Dockerfile?
2. What is the purpose of `COPY --from=builder`?
3. What is the difference between `python:3.11` and `python:3.11-slim`?
4. What would happen if we used a single-stage build instead?

---

## 🚀 Optional Improvements

* Add Docker Compose for multi-container setup
* Use environment variables for configuration
* Add logging and monitoring
* Deploy on AWS EC2 or Kubernetes

---

## 👨‍💻 Author

Built as a demo project to understand **Docker multi-stage builds** and production optimization.
