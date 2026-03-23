# AI Document Summarizer

<p align="center">
  <img src="assets/ai-document-summarizer.png" width="850">
</p>

An AI-powered document summarization tool built with Flask and JavaScript. This application transforms long-form text into a concise summary and structured key takeaways, with selectable output length and a fallback demo mode for portfolio-friendly use without API costs.

---

## 🚀 Features

- Paste long-form text and generate summaries instantly
- Select summary length: short, medium, or long
- Produces a clean summary + 3 key takeaways
- Input validation (empty, short, and oversized text handling)
- Live character counter and status feedback
- Demo mode fallback when no API key is present
- Smooth UI with loading state, animations, and dark mode toggle
- API-ready backend for real AI integration

---

## 🧠 Architecture Highlights

- Flask backend serving HTML and JSON API routes
- JavaScript frontend using async `fetch` requests
- Structured JSON parsing for reliable AI responses
- Clean separation between UI, logic, and API layer
- Demo-mode logic for zero-cost testing and showcasing

---

## 🛠 Tech Stack

- Python
- Flask
- JavaScript (Vanilla)
- HTML5 / CSS3
- python-dotenv
- OpenAI API
- gunicorn (production server)

---

## ▶️ Run Locally

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Create a .env file in the project root:
   OPENAI_API_KEY=your_api_key_here

4. Run the application:
   python app.py

5. Open your browser and go to:
   http://127.0.0.1:5000

🧪 Demo Mode

If no API key is configured, the app runs in demo mode, generating structured simulated summaries.

This allows:
• Free usage
• Portfolio demonstration
• No external dependencies required

🌐 Deployment

This application is production-ready and can be deployed using:
• Render
• Railway
• Fly.io

Start Command:
gunicorn app:app

🔮 Future Improvements

• File upload support (.txt, .pdf)
• Export summaries (PDF / DOCX)
• Persistent history (database integration)
• Side-by-side comparison view
• Real-time streaming summaries
• User accounts and saved sessions

📌 Project Purpose

This project demonstrates:
• Full-stack application development
• API integration patterns
• UI/UX design principles
• Deployment and production readiness

📄 License
This project is intended for educational and portfolio use.