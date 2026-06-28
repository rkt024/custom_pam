# 🏛️ PAM Office Portal — DOLMA Government System

> **Streamlit-based portal for Nepal's Department of Land Management and Archive (DOLMA)** — automates registration workflows, tracking, and quick actions for land revenue offices.

---

## 🚀 Deploy to Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub → **New app**
4. Set: Repo `rkt024/custom_pam`, Branch `main`, File `pam_final/app.py`
5. Click **Deploy** → live at `https://<your-app>.streamlit.app`

---

## 📁 Repository Structure

```
custom_pam/
├── pam_final/                    # Main Streamlit DOLMA Portal
│   ├── app.py                    # Entry point, routing, global styles
│   ├── config.py                 # Config: BASE_URL, PROCESS_IDs, PAGES
│   ├── .env.example              # Template for secrets
│   ├── requirements.txt          # Production dependencies
│   ├── components/
│   │   ├── sidebar.py            # Navigation, theme toggle, logout
│   │   └── table.py              # Data table renderer
│   ├── pages/
│   │   ├── login.py              # Authentication page
│   │   ├── dashboard.py          # Main dashboard & quick actions
│   │   └── check_ref_status.py   # Reference status checker
│   ├── services/
│   │   ├── data_service.py       # API data operations
│   │   ├── db_service.py         # SQLite database service
│   │   └── tracking_db_service.py# User tracking DB
│   ├── utils/
│   │   ├── api.py                # API client with auto-reauth
│   │   └── state.py              # Session state management
│   ├── .streamlit/config.toml    # Streamlit configuration
│   └── Dockerfile                # Container build (pam_final)
├── email_sender/                 # Email automation scripts
│   ├── multi_user/               # Batch email senders (DOLMA + Gmail)
│   └── single_user/              # Single-user email senders
├── Dockerfile                    # Root Dockerfile (builds full repo)
└── README.md
```

---

## 🏃 Local Development

```bash
cd pam_final
pip install -r requirements.txt
streamlit run app.py
```

## 🐳 Docker

```bash
# From repo root
docker build -t dolma-portal .
docker run -p 8501:8501 dolma-portal
```

## 🔧 Environment Variables

Copy `pam_final/.env.example` to `pam_final/.env` and configure:

| Variable | Description |
|----------|-------------|
| `TRACKING_DB_PATH` | Path to SQLite tracking database |
| `VERIFY_SSL` | Set `False` for internal networks |

---

## 📦 Requirements

- Python 3.11+
- Streamlit 1.57+
- See `pam_final/requirements.txt` for full list

## 📄 License

Government of Nepal — DOLMA
