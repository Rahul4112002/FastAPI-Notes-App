# 📝 Notes API

A simple and lightweight RESTful API for managing notes, built with **FastAPI** and **Pydantic**.

## 🚀 Features

- ✅ Create notes with title and content
- ✅ Retrieve all notes
- ✅ Fast and async API powered by FastAPI
- ✅ Automatic API documentation (Swagger UI & ReDoc)

## 🛠️ Tech Stack

- **Python** 3.12+
- **FastAPI** - Modern, fast web framework
- **Pydantic** - Data validation using Python type annotations

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/notes-api.git
   cd notes-api
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   Or using `uv`:

   ```bash
   uv sync
   ```

3. **Run the server**
   ```bash
   uvicorn app.main:app --reload
   ```

## 📖 API Endpoints

| Method | Endpoint | Description       |
| ------ | -------- | ----------------- |
| POST   | `/notes` | Create a new note |
| GET    | `/notes` | Get all notes     |

## 📝 Request/Response Examples

### Create a Note

**POST** `/notes`

```json
{
  "title": "My First Note",
  "content": "This is the content of my note."
}
```

**Response:**

```json
{
  "result": "Notes is Created",
  "Notes": [
    {
      "title": "My First Note",
      "content": "This is the content of my note."
    }
  ]
}
```

### Get All Notes

**GET** `/notes`

**Response:**

```json
{
  "Notes": [
    {
      "title": "My First Note",
      "content": "This is the content of my note."
    }
  ]
}
```

## 📚 API Documentation

Once the server is running, access the interactive API docs at:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

⭐ If you found this project helpful, please give it a star!
