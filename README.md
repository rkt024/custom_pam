# PAM Office Portal — DOLMA Government System

> **Streamlit-based portal for Nepal's Department of Land Management and Archive (DOLMA)** — automates registration workflows, tracking, and quick actions for land revenue offices.

---

## 📁 Repository Structure

```
custom_pam/
├── pam_final/                    # Main Streamlit DOLMA Portal
│   ├── app.py                    # Entry point, routing, global styles
│   ├── config.py                 # Config: BASE_URL, PROCESS_IDs, PAGES
│   ├── .env                      # Secrets (NOT tracked — see .env.example)
│   ├── tracking.db               # SQLite: checked/verified references
│   ├── run_pam_app.bat           # Windows launcher
│   ├── requirements.txt          # Production dependencies
│   ├── requirements-dev.txt      # Dev tools (ruff, mypy, pytest)
│   ├── components/
│   │   ├── sidebar.py            # Navigation, theme toggle, logout
│   │   └── table.py              # Render tables with actions
│   ├── pages/
│   │   ├── login.py              # Login form + API authentication
│   │   ├── dashboard.py          # Quick Transfer/Return actions
│   │   └── check_ref_status.py   # Detailed reference lookup + timeline
│   ├── services/
│   │   ├── data_service.py       # API calls: fetch, transfer, return, verify
│   │   └── tracking_db_service.py # SQLite: mark checked/verified
│   └── utils/
│       ├── api.py                # HTTP layer with auto re-login on 401/403
│       └── state.py              # Session state init + flash messages
│
├── email_sender/                 # Email automation tools (separate module)
│   ├── single_user/              # Gmail + DOLMA single-user
│   ├── multi_user/               # Gmail + DOLMA multi-user
│   └── requirements.txt          # Email module dependencies
│
├── README.md                     # This file
└── .gitignore                    # Root gitignore
```

---

## ✨ Features

### Main Portal (`pam_final/`)
- **Secure Login** — Authenticates against `public.dolma.gov.np` with auto token refresh on expiry
- **Dashboard** — Quick Transfer/Return with 7-digit reference validation
- **Workspace Pages** — 12 registration processes (Rokka, Fukuwa, Likhat Parit, etc.)
- **Reference Tracking** — Mark/unmark verified references (persisted in SQLite)
- **Detail View** — Expand rows to see municipality, agency, property details
- **Check Reference Status** — Full timeline with status codes (SD, Checker, LRIMS, Bank, etc.)
- **CSV Export** — Download filtered table data
- **Theme Toggle** — Light/Dark mode
- **Cache Management** — One-click cache clear

### Email Sender (`email_sender/`)
- Single-user & multi-user Gmail automation
- DOLMA notification emails
- Streamlit UI for configuration

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Access to `public.dolma.gov.np` (government credentials)

### Installation

```bash
# Clone the repo
git clone https://github.com/rkt024/custom_pam.git
cd custom_pam/pam_final

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install production dependencies
pip install -r requirements.txt

# Copy and configure environment
cp .env.example .env
# Edit .env with your settings (see Configuration below)
```

### Configuration (`.env`)

```bash
# Database
TRACKING_DB_PATH=tracking.db

# SSL Verification (set to True in production)
VERIFY_SSL=False

# Optional: Default credentials for auto-login testing
# DOLMA_USERNAME=your_username
# DOLMA_PASSWORD=your_password
```

### Run Locally

```bash
streamlit run app.py
# Opens at http://localhost:8501
```

### Windows Launcher
Double-click `run_pam_app.bat` — activates venv and starts Streamlit.

---

## 🔧 Development

### Install Dev Dependencies
```bash
pip install -r requirements-dev.txt
```

### Linting & Formatting (Ruff)
```bash
ruff check .        # Lint
ruff format .       # Format
ruff check . --fix  # Auto-fix
```

### Type Checking (MyPy)
```bash
mypy .
```

### Run Tests
```bash
pytest
pytest --cov        # With coverage
```

### Pre-commit Hooks (Optional)
```bash
pip install pre-commit
pre-commit install
```

---

## 📖 Usage Guide

### Pages & Workspaces
| Page | Process ID | Purpose |
|------|------------|---------|
| Dashboard | — | Quick Transfer/Return for any 7-digit ref |
| Check Ref Status | — | Full timeline + LRIMS status lookup |
| Rokka/Fukuwa | 8,15 | Forward/Transfer/Return/Verify with detail view |
| Likhat Parit | 1 | Document verification |
| Jagga Darta | 2 | Land registration |
| Namsari | 3 | Name transfer |
| Dakhil Kharej | 4 | Entry/Exit records |
| Samsodan | 5 | Amendment |
| Halsabik | 7 | Re-verification |
| Apartment | 16 | Apartment registration |
| Pratilipi | 21 | Copy issuance |
| Guthi Adhinastha | 22 | Trust property |

### Actions Available
| Action | Pages | Description |
|--------|-------|-------------|
| **Transfer** | All | Send reference to next authority |
| **Return** | All | Send back with remarks |
| **Verify/Forward** | Rokka/Fukuwa | Confirm verification |
| **Mark Verified** | Rokka/Fukuwa | Local tracking (green badge) |
| **View Details** | Rokka/Fukuwa | Municipality, agency, property info |

### Status Codes (Check Ref Status)
| Code | Meaning |
|------|---------|
| 1 | सब्द्ध मा पेश गरिएको (Submitted) |
| 6 | चेकरबाट मेकरमा फिर्ता (Returned to maker) |
| 8 | चेकरको मा पठाइएको (Sent to checker) |
| 30 | LRIMS मा ट्रान्सफर्ड (Transferred to LRIMS) |
| 31 | भू-सेवा/मेकरको ड्राफ्टमा (Draft at maker) |
| 32 | बँकले रुजु गराउन SD मा पठाएको (Bank sent to SD) |
| 33 | SD ले बँकको एप्रुभरको मा पठाएको (SD sent to bank approver) |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│         Streamlit Frontend          │
│  (pages/, components/, sidebar.py)  │
└──────────────┬──────────────────────┘
               │ Session State
               ▼
┌─────────────────────────────────────┐
│        Services Layer               │
│  data_service.py  |  tracking_db_  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│          API Layer (utils/api.py)   │
│  - requests.Session per user       │
│  - Auto re-login on 401/403        │
│  - SSL verification toggle         │
└──────────────┬──────────────────────┘
               │ HTTPS
               ▼
┌─────────────────────────────────────┐
│      public.dolma.gov.np API        │
│  /pam/api/auth/login               │
│  /pam/app/allregprocess            │
│  /pam/app/rokka/application/detail/│
│  /pam/app/refrencedetails/         │
│  /pam/app/*/data/send/             │
└─────────────────────────────────────┘
```

---

## 🔐 Security Notes

- **Never commit `.env`** — Contains credentials; already in `.gitignore`
- **`VERIFY_SSL=False`** — Development only. Set `TRUE` in production
- **Passwords stored in session** — Only for auto re-login; consider token-only storage
- **Government system** — Ensure compliance with Nepal data policies

---

## 📦 Deployment

### Docker (Recommended)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY pam_final/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY pam_final/ .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
```

### Systemd Service (Linux)
```ini
# /etc/systemd/system/pam-portal.service
[Unit]
Description=PAM DOLMA Portal
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/pam_final
Environment=PATH=/opt/pam_final/.venv/bin
ExecStart=/opt/pam_final/.venv/bin/streamlit run app.py --server.address=0.0.0.0
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

### Streamlit Cloud
1. Push to GitHub
2. Connect at <https://streamlit.io/cloud>
3. Set `pam_final/app.py` as entry point
4. Add secrets in dashboard (TRACKING_DB_PATH, VERIFY_SSL)

---

## 📄 License

Internal use — Department of Land Management and Archive, Nepal.

---

## 👤 Author

**Raju Tamang** ([@rkt024](https://github.com/rkt024))

- GitHub: `rkt024`
- Email: `rajkumar7pgdca24@gmail.com`

---

## 🙏 Acknowledgments

- Nepal Government — DOLMA system APIs
- Streamlit — Rapid prototyping framework
- Contributors & testers in land revenue offices