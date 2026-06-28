# DOLMA Office Portal - Streamlit App

## 🏛️ DOLMA Office Portal
Department of Land Management and Archive - Government of Nepal

A Streamlit-based portal for managing land registration processes including Rokka, Fukuwa, Likhat Parit, and more.

## 🚀 Deployment

### ⚠️ Important: Vercel Compatibility

**Streamlit apps cannot run on Vercel.** Vercel's serverless architecture (10s timeout, no persistent processes, no WebSocket support) is incompatible with Streamlit's long-running server model.

### ✅ Recommended: Streamlit Community Cloud (Free)

The easiest and free way to deploy this app:

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click **"New app"**
5. Select repo: `rkt024/custom_pam`, branch: `main`, file: `pam_final/app.py`
6. Click **"Deploy"**

Your app will be live at `https://your-app-name.streamlit.app`

### Alternative Platforms

| Platform | Free Tier | WebSocket | Setup |
|----------|-----------|-----------|-------|
| **Streamlit Cloud** | ✅ | ✅ | 1-click |
| **Render** | ✅ | ✅ | Docker/Python |
| **Railway** | ✅ | ✅ | Python deploy |

## 🏃 Local Development

```bash
cd pam_final
pip install -r requirements.txt
streamlit run app.py
```

## 🔧 Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
TRACKING_DB_PATH=tracking.db
VERIFY_SSL=False
```

## 📁 Project Structure

```
pam_final/
├── app.py                 # Main Streamlit app
├── config.py              # App configuration
├── components/            # Reusable UI components
│   ├── sidebar.py         # Navigation sidebar
│   └── table.py           # Data table renderer
├── pages/                 # Page modules
│   ├── login.py           # Authentication
│   ├── dashboard.py       # Main dashboard
│   └── check_ref_status.py # Reference status checker
├── services/              # Business logic
│   ├── data_service.py    # API data operations
│   ├── db_service.py      # SQLite database service
│   └── tracking_db_service.py # User tracking
├── utils/                 # Utilities
│   ├── api.py             # API client with auto-reauth
│   └── state.py           # Session state management
├── .streamlit/config.toml # Streamlit configuration
└── requirements.txt       # Python dependencies
```
