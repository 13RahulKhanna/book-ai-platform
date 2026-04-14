# 📚 Book AI Platform

## 🚀 Overview

An AI-powered full-stack web application that:

* Scrapes book data from the web
* Stores and manages it using Django REST Framework
* Generates AI-based insights (summary, genre)
* Supports intelligent Q&A using a RAG-like pipeline
* Displays results with a modern React UI

---

## 🛠️ Tech Stack

### Backend

* Django REST Framework
* Python
* BeautifulSoup (Web Scraping)

### Frontend

* ReactJS
* Tailwind CSS
* Axios

### AI Integration

* Groq (LLM API)

---

## ⚙️ Features

### 📚 Book Management

* Fetch and display all books
* Store metadata (title, description, price, URL)

### 🤖 AI Features

* **Summary Generation**
* **Genre Classification**
* **RAG-based Question Answering**
* **Book Recommendations**

### ✨ UI/UX

* Modern responsive design
* Animated particle background
* Modal-based interactions

---

## 📡 API Endpoints

### GET APIs

* `/books/` → List all books
* `/books/<id>/summary/` → Get book summary
* `/books/<id>/genre/` → Get genre
* `/books/<id>/recommend/` → Get related books

### POST APIs

* `/ask/` → Ask questions about books (RAG)

### Automation

* `/scrape/` → Scrape books from web

---

## 🧠 RAG Implementation

The system uses a retrieval-based approach:

* Extracts keywords from user query
* Filters relevant books from database
* Sends only relevant context to LLM
* Generates contextual answers

---

## 💱 Data Processing

* Converted prices from GBP (£) to INR (₹)
* Handled encoding issues during scraping
* Cleaned and formatted data before storage

---

## 🧪 Sample Queries

* What are these books about?
* Recommend similar books
* What genre is this book?
* Which books are good for beginners?

---


![Books](screenshots/s1.png)

![Summary](screenshots/s2.png)

![QA](screenshots/s3.png)


---

## 💻 Setup Instructions

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

---

### Frontend

```bash
cd frontend
npm install
npm start
```

---

## 📦 Project Structure

```
backend/
frontend/
README.md
requirements.txt
```

---

## 👨‍💻 Author

Rahul Khanna 🚀
