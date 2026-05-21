````md
# 🌶️ SpiceGarden AI Chatbot

An intelligent Django-based restaurant assistant chatbot designed for SpiceGarden Restaurant.  
The system uses Machine Learning and Natural Language Processing (NLP) to provide smart responses to customer queries regarding menus, bookings, timings, restaurant information, and customer support.

---

## ✨ Overview

SpiceGarden AI Chatbot is a web-based virtual assistant that improves customer interaction and automates restaurant support services.  
The chatbot is trained using machine learning techniques and integrated into a Django web application to deliver real-time conversational responses.

This project demonstrates the integration of:

- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Web Development with Django

---

## 🚀 Key Features

### 🤖 AI-Powered Chatbot
- Understands customer questions
- Provides intelligent automated responses
- Handles restaurant-related conversations

### 🍽️ Menu Assistance
- Helps users explore food items
- Answers menu-related queries

### 📅 Table Booking Support
- Assists customers with reservation inquiries

### ⏰ Restaurant Information
- Opening and closing timings
- Contact and location details

### 💬 Customer Support
- Handles general customer questions
- Complaint and feedback assistance

### 🧠 Machine Learning Integration
- Intent classification using Scikit-learn
- NLP preprocessing for better responses

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Programming |
| Django | Web Framework |
| Scikit-learn | Machine Learning |
| HTML/CSS | Frontend Design |
| JavaScript | Client-side Interaction |
| SQLite | Database |
| NLP | Text Processing |

---

# 📂 Project Structure

```bash
SpiceGarden/
│
├── chatbot/
│   ├── migrations/
│   ├── templates/
│   ├── chatbot_app.py
│   ├── chatbot_train.py
│   ├── chatbot_preprocess.py
│   ├── chatbot_intents.py
│   ├── views.py
│   ├── models.py
│   └── urls.py
│
├── spicegarden/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── templates/
├── static/
├── manage.py
├── requirements.txt
└── db.sqlite3
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/ashtami-kp/SpiceGarden.git
```

---

## 2️⃣ Navigate to Project Folder

```bash
cd SpiceGarden
```

---

## 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5️⃣ Run Database Migrations

```bash
python manage.py migrate
```

---

## 6️⃣ Start Development Server

```bash
python manage.py runserver
```

---

# 🌐 Access Application

Open your browser and visit:

```bash
http://127.0.0.1:8000/
```

---

# 🧠 Machine Learning Workflow

The chatbot follows these steps:

1. User enters a query
2. Text preprocessing is performed
3. Intent classification using ML model
4. Best response prediction
5. Response displayed to user

---

# 📸 Screenshots

## Home Page

Add screenshots inside a `screenshots` folder.

Example:

```md
![Homepage](screenshots/homepage.png)
```

---

# 🔮 Future Improvements

- Voice Assistant Integration
- Multi-language Support
- Online Table Reservation System
- Payment Gateway Integration
- Admin Analytics Dashboard
- Deep Learning-based NLP

---

# 👩‍💻 Developer

## Ashtami KP

GitHub: https://github.com/ashtami-kp

---

# ⭐ Support

If you like this project:

- ⭐ Star this repository
- 🍴 Fork the repository
- 📢 Share with others

---

# 📄 License

This project is developed for educational and learning purposes.

---

# 🙌 Acknowledgements

- Django Documentation
- Scikit-learn Documentation
- Python Community
- Open Source Contributors
````
