# JobDash Streamlit

## Përshkrimi
JobDash Streamlit është një aplikacion Full-Stack i ndërtuar me Python dhe Streamlit që grumbullon vende pune nga API dhe Web Scraping, i ruan në një bazë të dhënash SQLite, vizualizon trendet e tregut dhe u lejon përdoruesve të ruajnë vendet e punës që u interesojnë.

## Instalimi

### 1. Klononi ose shkarkoni projektin
Vendosni projektin në kompjuterin tuaj.

### 2. Krijoni një Virtual Environment
```bash
python -m venv venv
```

### 3. Aktivizoni Virtual Environment
Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

### 4. Instaloni varësitë
```bash
pip install -r requirements.txt
```

### 5. Nisni aplikacionin
```bash
python -m streamlit run app.py
```

## Si të përdoret aplikacioni

### Hapi 1 – Regjistrimi
- Hapni aplikacionin.
- Zgjidhni skedën **Register**.
- Krijoni një username dhe password.

### Hapi 2 – Login
- Kaloni te skeda **Login**.
- Hyni me kredencialet që sapo krijuat.

### Hapi 3 – Dashboard
Pas hyrjes do të shfaqet dashboard-i.

Sidebar:
- Shfaq përdoruesin aktiv.
- Mund të shkruani aftësitë (skills) për Smart Match.
- Mund të bëni Logout.

### Job Board
- **Sync Remotive API Jobs** merr vende pune në kohë reale nga API.
- **Scrape Python.org Jobs** merr vende pune përmes Web Scraping.
- Çdo vend pune mund të ruhet në Tracker.

### Market Analytics
- Vizualizon statistika me Plotly.
- Grafiku i vendeve të punës sipas kompanisë.
- Grafiku sipas lokacionit.

### My Tracking List
- Shfaq vendet e ruajtura.
- Lejon ndjekjen personale të aplikimeve të ruajtura.

## Si plotësohen kriteret e projektit

| Kriteri | Implementimi |
|---------|--------------|
| Variables | Variabla përdoren në të gjitha modulet |
| Loops | `for` përdoret për listat e vendeve të punës |
| Conditional Statements | `if`, `elif`, `else` përdoren për login, validime dhe Smart Match |
| Functions | Çdo modul përmban funksione/metoda |
| Data Structures | Lista, Dictionary, DataFrame dhe Dataclass |
| OOP | Klasat `DatabaseManager`, `Authenticator`, `Job`, `User`, `RemotiveClient`, `PythonOrgScraper` |
| Error Handling | `try/except` dhe Custom Exceptions |
| Data Manipulation & Visualization | Pandas dhe Plotly |
| API Development | Integrimi me Remotive API |
| Web Scraping | BeautifulSoup për Python.org |
| Database Management | SQLite |
| Authentication & Authorization | Regjistrim, Login dhe Role |
| Project Structure | Projekt modular me folderë të ndarë |
| Originality | Smart Match Score bazuar në aftësitë e përdoruesit |
| Functionality | Kërkim, agregim, ruajtje, vizualizim dhe tracker personal |

## Teknologjitë
- Python
- Streamlit
- SQLite
- Pandas
- Plotly
- Requests
- BeautifulSoup4
- Bcrypt
- Python-dotenv

## Struktura e Projektit
```text
job_dash_streamlit/
├── app.py
├── config.py
├── requirements.txt
├── api/
├── auth/
├── database/
├── models/
├── scrapers/
├── utils/
├── visualization/
└── data/
```

## Autor
Projekt i zhvilluar për lëndën Python Advanced.
