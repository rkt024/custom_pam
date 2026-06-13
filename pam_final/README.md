# DOLMA Office Portal

A Streamlit-based web application for the Department of Land Management and Archive (DOLMA) — Nepal's public land registration portal at [public.dolma.gov.np](https://public.dolma.gov.np).

## Features

- **Secure Login** — Authenticates against DOLMA API with automatic token refresh on expiry
- **Dashboard** — Quick Transfer/Return actions for reference numbers
- **Process Management** — View and manage registrations across 12 land processes:
  - Rokka/Fukuwa, Likhat Parit, Samsodan, Halsabik
  - Namsari, Pratilipi, Guthi Adhinastha
  - Dakhil Kharej, Apartment, Jagga Darta
- **Reference Status Lookup** — Detailed timeline and status history for any reference number
- **Verification Tracking** — Local SQLite database to mark references as checked/verified
- **CSV Export** — Download filtered table data
- **Dark/Light Theme** — User preference persisted in session

## Architecture

```
pam_final/
├── app.py                      # Entry point, routing, global styles
├── config.py                   # Configuration: URLs, process IDs, pagination
├── .env                        # Environment variables (not committed)
├── tracking.db                 # SQLite database for verification tracking
├── components/
│   ├── sidebar.py              # Navigation, theme toggle, logout
│   └── table.py                # Paginated, searchable, sortable tables
├── pages/
│   ├── login.py                # Login form + authentication
│   ├── dashboard.py            # Quick Transfer/Return actions
│   └── check_ref_status.py     # Reference detail view with timeline
├── services/
│   ├── data_service.py         # API operations: fetch, transfer, return, verify
│   └── tracking_db_service.py  # SQLite CRUD for checked references
└── utils/
    ├── api.py                  # HTTP client with auto re-login on 401/403
    └── state.py                # Session state initialization + flash messages
```

## Prerequisites

- Python 3.10+
- DOLMA portal credentials (username/password)
- Network access to `https://public.dolma.gov.np`

## Installation

```bash
# Clone the repository
git clone https://github.com/rkt024/custom_pam.git
cd custom_pam/pam_final

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in `pam_final/`:

```env
# Required: Database path for verification tracking
TRACKING_DB_PATH=tracking.db

# Optional: Enable SSL verification (default: false for compatibility)
VERIFY_SSL=true
```

## Usage

```bash
# Run the Streamlit app
streamlit run app.py

# Or use the Windows batch file
run_pam_app.bat
```

The app will be available at `http://localhost:8501`

## Pages

| Page | Purpose |
|------|---------|
| **Dashboard** | Quick Transfer/Return by reference number |
| **Check Ref Status** | Full detail view with status timeline |
| **Process Pages** (11) | Paginated tables with search, sort, export |

## Actions Available

| Action | Description | Available On |
|--------|-------------|--------------|
| **Transfer** | Forward reference to next stage | Dashboard, Table rows, Expanded view |
| **Return** | Send back with remarks | Dashboard, Table rows, Expanded view |
| **Verify** | Mark as verified (Fukuwa only) | Expanded view |
| **Mark Verified** | Local tracking (green badge) | Rokka expanded view |

## Development

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Format code
ruff format .

# Lint
ruff check .

# Type check
mypy .
```

## Project Structure Details

### Configuration (`config.py`)
- `BASE_URL` — DOLMA API base URL
- `BASE_HEADERS` — Default request headers
- `PAGES` — Available workspace pages
- `PROCESS_IDS` — Mapping of page names to process IDs
- `ROWS_PER_PAGE` — Table pagination size

### Services
- **data_service.py** — All API interactions with caching (`@st.cache_data`)
- **tracking_db_service.py** — SQLite operations for local verification state

### Utilities
- **api.py** — `requests.Session` wrapper with automatic re-authentication
- **state.py** — Centralized session state initialization

## Security Notes

- Credentials are stored only in-memory during session (Streamlit `session_state`)
- `VERIFY_SSL=False` by default for compatibility — set `VERIFY_SSL=true` in `.env` for production
- `.env` file is gitignored — never commit secrets
- Passwords are sent only to DOLMA's `/pam/api/auth/login` endpoint

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Run linting/formatting
5. Submit a PR

## License

Internal tool for DOLMA office use. Not for public distribution.