# 📚 LearnMate AI

LearnMate AI is an AI-powered PDF learning assistant that helps students generate study materials from PDF documents using Artificial Intelligence.

## ✨ Features

- 🔐 User Registration & Login
- 📄 Upload PDF Documents
- 📝 AI Summary Generation
- 📖 AI Notes Generation
- 🧠 Flashcard Generation
- ❓ Quiz Generation
- 📅 Study Plan Generation
- 💬 Ask Questions from PDF
- 📊 Dashboard with Statistics
- 🕒 Activity History
- 💾 Save Generated Content
- ⬇️ Download Notes, Flashcards, and Quizzes
- 🗑️ Delete Saved Content

---

## 🛠️ Technologies Used

### Frontend
- Streamlit

### Backend
- Python

### Database
- SQLite

### AI Model
- Groq API (Llama Model)

### Libraries
- PyPDF2
- PyMuPDF
- bcrypt
- python-dotenv
- pandas

---

## 📁 Project Structure

```
LearnMate AI/
│
├── assets/
├── database/
├── uploads/
├── summaries/
├── static/
│
├── app.py
├── auth.py
├── database.py
├── ai_service.py
├── pdf_service.py
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

Or download the project as a ZIP file.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` File

Create a file named `.env` in the project folder and add:

```text
GROQ_API_KEY=your_groq_api_key_here
```

### 6. Run the Application

```bash
streamlit run app.py
```

---

## 📸 Main Modules

- Home
- Dashboard
- Documents
- Saved Notes
- Saved Flashcards
- Saved Quizzes
- History
- Settings

---

## 👨‍💻 Developed By

- Abeer
- Pranjal

---

## 📄 License

This project was developed for academic purposes as a college minor project.