# 🏛️ DOLMA Office Portal

**Department of Land Management and Archive — Government of Nepal**

A Streamlit portal for managing land registration processes (Rokka, Fukuwa, Likhat Parit, and more).

---

## 🚀 Deploy to Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click **New app**
5. Set:
   - **Repo:** `rkt024/custom_pam`
   - **Branch:** `main`
   - **Main file path:** `pam_final/app.py`
6. Click **Deploy**

Your app will be live at `https://<your-app>.streamlit.app`

---

## 🏃 Local Development

```bash
cd pam_final
pip install -r requirements.txt
streamlit run app.py
```

## 🐳 Docker

```bash
docker build -t dolma-portal .
docker run -p 8501:8501 dolma-portal
```

## 🔧 Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
TRACKING_DB_PATH=tracking.db
VERIFY_SSL=False
```

---

## 📁 Project Structure

```
custom_pam/
├── pam_final/               # Main Streamlit app
│   ├── app.py               # Entry point
│   ├── config.py            # App configuration
│   ├── components/          # Reusable UI components
│   ├── pages/               # Page modules
│   ├── services/            # Business logic
│   ├── utils/               # Utilities
│   ├── .streamlit/          # Streamlit config
│   ├── requirements.txt     # Python deps
│   └── Dockerfile           # Container build
├── email_sender/            # Email automation scripts
├── Dockerfile               # Root Dockerfile
└── README.md
```

## 📋 Requirements

- Python 3.11+
- Streamlit 1.57+

## 📄 License

Government of Nepal — DOLMA
