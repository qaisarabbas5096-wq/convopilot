# ConvoPilot MVP v2 🚀

ConvoPilot is an AI-powered **Sales Call Analyzer** that lets you upload an audio file, get a transcript, and instantly see AI-generated insights.

---

## 📂 Project Structure
```
ConvoPilot_MVP_v2/
│
├── backend/
│   ├── main.py              # FastAPI backend code
│   ├── requirements.txt     # Dependencies
│   ├── .env.example         # Add your OpenAI API key here
│
├── frontend/
│   └── index.html           # Web app UI
│
└── uploads/                 # Audio files are stored here
```

---

## ⚙️ Setup Instructions

### 1️⃣ Backend Setup
1. Open terminal and navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

3. Activate it:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and put your **OpenAI API key** inside:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   ```

6. Run the server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

---

### 2️⃣ Frontend Setup
1. Open `frontend/index.html` directly in your browser.  
2. Upload an audio file (`.mp3`, `.wav`, etc).  
3. Wait a few seconds ⏳.  
4. See **Transcript + AI Analysis** instantly.  

---

## ✅ Features
- Upload audio calls  
- Transcribe with **GPT-4o-transcribe**  
- AI analysis of key points, sentiment, and follow-ups  
- Simple, clean web interface  

---

## 🔮 Next Steps (Optional)
- Add **user login/signup**  
- Track usage & add credits system  
- Deploy to cloud (Render / Vercel / AWS / Google Cloud)  
- Add **payments (Stripe/PayPal)** to monetize  

---

Made with ❤️ using FastAPI + OpenAI + Vanilla JS  
"# convopilot" 
