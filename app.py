# V45 ADMINCUT AI ELITE
# DEL 1 AF 6
# app.py

import os
import json
import uuid
import html
import threading
import webbrowser
import urllib.parse

from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs


# ============================================================
# SYSTEM
# ============================================================

HOST = "127.0.0.1"
PORT = 8000

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

SETTINGS_FILE = os.path.join(DATA_DIR, "settings.json")
EMPLOYEES_FILE = os.path.join(DATA_DIR, "employees.json")
ABSENCE_FILE = os.path.join(DATA_DIR, "absence.json")
PROBLEMS_FILE = os.path.join(DATA_DIR, "problems.json")
RENTALS_FILE = os.path.join(DATA_DIR, "rentals.json")
AI_HISTORY_FILE = os.path.join(DATA_DIR, "ai_history.json")
ARCHIVE_FILE = os.path.join(DATA_DIR, "archive.json")


# ============================================================
# COLORS
# ============================================================

COLOR_BG = "#1f242b"
COLOR_BG_2 = "#2a313b"
COLOR_PANEL = "#39414c"
COLOR_CARD = "#4a535f"
COLOR_BORDER = "#d7b95f"

COLOR_TEXT = "#f3f4f6"
COLOR_MUTED = "#c6ccd4"
COLOR_GOLD = "#f0c94d"
COLOR_GOLD_STRONG = "#ffe27a"

COLOR_GREEN = "#5ed37b"
COLOR_YELLOW = "#f2c24f"
COLOR_ORANGE = "#ff9b47"
COLOR_RED = "#ff6363"


# ============================================================
# DEFAULT SETTINGS
# ============================================================

DEFAULT_SETTINGS = {
    "company_name": "AdminCut AI",
    "company_type": "QWANTI",
    "company_note": "",
    "language": "da",
    "stress_sensitivity": "normal",
    "bonus_mode": True,
    "alert_mode": True
}


# ============================================================
# TEXTS
# ============================================================

TEXTS = {
    "da": {
        "title": "QWANTI AdminCut AI Elite",
        "subtitle": "AI-baseret analyse af medarbejdere, fravær, problemer, udstyr, kapacitet og driftsrisiko.",
        "dashboard": "Dashboard",
        "company": "Firmaopsætning",
        "employees": "Medarbejdere",
        "absence": "Fravær",
        "problems": "Problemer / Opgaver",
        "rentals": "Lejeudstyr",
        "analysis": "AI Analyse",
        "history": "Historik",
        "test": "Test Lab",
        "plans": "Abonnement",

        "save": "Gem",
        "delete": "Slet",
        "resolve": "Løs",
        "reopen": "Genåbn",

        "company_name": "Firmanavn",
        "company_type": "Virksomhedstype",
        "company_note": "Kort firmabeskrivelse",
        "language": "Sprog",
        "stress_sensitivity": "Stressfølsomhed",
        "bonus_mode": "Bonus-forslag",
        "alert_mode": "Advarsler",

        "name": "Navn",
        "department": "Afdeling",
        "team": "Team",
        "position": "Stilling",
        "hours": "Timer pr. uge",

        "reason": "Årsag",
        "from_date": "Fra dato",
        "to_date": "Til dato",

        "problem_title": "Problem titel",
        "priority": "Prioritet",
        "owner": "Ansvarlig",
        "description": "Beskrivelse",

        "equipment_name": "Udstyr",
        "equipment_type": "Udstyrstype",
        "borrowed_by": "Lånt af",
        "return_date": "Tilbagelevering",
        "status": "Status",

        "score": "AI Score",
        "capacity": "Kapacitet",
        "trend": "Trend",
        "departments_total": "Afdelinger",
        "employees_total": "Medarbejdere",
        "problem_total": "Aktive problemer",

        "manager_report": "Chefbriefing",
        "manager_report_text": "AI-systemet samler virksomhedens største risiko, næste sandsynlige problem og bedste handling.",
        "prediction": "AI Forudsigelse",
        "best_action": "Bedste Handling",
        "critical_warning": "KRITISK ADVARSEL",

        "risk_stable": "Stabil Drift",
        "risk_pressure": "Pres Opstår",
        "risk_high": "Høj Risiko",
        "risk_breakdown": "Fare for Sammenbrud",

        "trend_up": "Stigende Risiko",
        "trend_down": "Faldende Risiko",
        "trend_flat": "Stabil Risiko",

        "stable": "Stabil",
        "warning": "Presset",
        "critical": "Kritisk",
        "danger": "Farlig",

        "add_employee": "Tilføj medarbejder",
        "register_absence": "Registrer fravær",
        "add_problem": "Opret problem / opgave",
        "add_rental": "Tilføj lejeudstyr",

        "employee_list": "Medarbejderliste",
        "absence_list": "Fraværsoverblik",
        "problem_list": "Problemoversigt",
        "rental_list": "Lejeudstyrsoverblik",
        "archive": "Arkiv",
        "resolved_items": "Løste elementer",

        "notes_input": "Chefens frie noter",
        "notes_input_text": "Skriv rodede noter. AI forsøger at udlede fravær, problemer, udstyr og risici automatisk.",
        "analyze_notes": "Analyser noter",
        "notes_placeholder": "Eksempel: To medarbejdere er syge i lageret, trucken er gået i stykker, og Anne virker stresset.",

        "load_demo": "Indlæs demo-data",
        "reset_all": "Nulstil alt",
        "scenario_normal": "Scenario: Normal dag",
        "scenario_pressure": "Scenario: Presset dag",
        "scenario_critical": "Scenario: Kritisk dag",
        "scenario_breakdown": "Scenario: Næsten sammenbrud",

        "starter_plan": "Starter",
        "pro_plan": "Pro",
        "elite_plan": "Elite",
        "per_month": "pr. måned",

        "no_employees": "Ingen medarbejdere endnu.",
        "no_absence": "Ingen aktivt fravær.",
        "no_problems": "Ingen aktive problemer.",
        "no_rentals": "Intet aktivt lejeudstyr.",
        "no_archive": "Ingen arkiverede elementer endnu.",
        "no_history": "Ingen historik endnu.",
        "create_first": "Tilføj medarbejdere og afdelinger først, så AI-motoren kan analysere virksomheden.",

        "placeholder_company_name": "Fx AdminCut AI",
        "placeholder_company_type": "Fx Lager, produktion, kontor, køkken",
        "placeholder_company_note": "Fx 24 ansatte fordelt på lager, kontor og produktion.",
        "placeholder_employee_name": "Fx Bo Hansen",
        "placeholder_department": "Fx Lager",
        "placeholder_team": "Fx Morgenhold",
        "placeholder_position": "Fx Lagermedarbejder",
        "placeholder_reason": "Fx Sygdom, barn syg, stress",
        "placeholder_problem": "Fx For få folk på lageret",
        "placeholder_owner": "Fx Maria Jensen",
        "placeholder_description": "Skriv hvad problemet er, og hvad chefen bør vide",
        "placeholder_equipment_name": "Fx Trailer, firmabil, nøglekort",
        "placeholder_equipment_type": "Fx Trailer, bil, maskine",
        "placeholder_borrowed_by": "Fx Lager eller Daniel Olsen",

        "lang_da": "Dansk",
        "lang_en": "English"
    },

    "en": {
        "title": "QWANTI AdminCut AI Elite",
        "subtitle": "AI-based analysis of employees, absence, problems, equipment, capacity and operational risk.",
        "dashboard": "Dashboard",
        "company": "Company Setup",
        "employees": "Employees",
        "absence": "Absence",
        "problems": "Problems / Tasks",
        "rentals": "Rental Equipment",
        "analysis": "AI Analysis",
        "history": "History",
        "test": "Test Lab",
        "plans": "Subscription",

        "save": "Save",
        "delete": "Delete",
        "resolve": "Resolve",
        "reopen": "Reopen",

        "company_name": "Company Name",
        "company_type": "Company Type",
        "company_note": "Short Company Description",
        "language": "Language",
        "stress_sensitivity": "Stress Sensitivity",
        "bonus_mode": "Bonus Suggestions",
        "alert_mode": "Alerts",

        "name": "Name",
        "department": "Department",
        "team": "Team",
        "position": "Position",
        "hours": "Hours per Week",

        "reason": "Reason",
        "from_date": "From Date",
        "to_date": "To Date",

        "problem_title": "Problem Title",
        "priority": "Priority",
        "owner": "Owner",
        "description": "Description",

        "equipment_name": "Equipment",
        "equipment_type": "Equipment Type",
        "borrowed_by": "Borrowed By",
        "return_date": "Return Date",
        "status": "Status",

        "score": "AI Score",
        "capacity": "Capacity",
        "trend": "Trend",
        "departments_total": "Departments",
        "employees_total": "Employees",
        "problem_total": "Active Problems",

        "manager_report": "Manager Brief",
        "manager_report_text": "The AI system summarizes the company’s biggest risk, next likely problem and best action.",
        "prediction": "AI Prediction",
        "best_action": "Best Action",
        "critical_warning": "CRITICAL WARNING",

        "risk_stable": "Stable Operation",
        "risk_pressure": "Pressure Rising",
        "risk_high": "High Risk",
        "risk_breakdown": "Risk of Breakdown",

        "trend_up": "Risk Rising",
        "trend_down": "Risk Falling",
        "trend_flat": "Risk Stable",

        "stable": "Stable",
        "warning": "Warning",
        "critical": "Critical",
        "danger": "Danger",

        "add_employee": "Add Employee",
        "register_absence": "Register Absence",
        "add_problem": "Create Problem / Task",
        "add_rental": "Add Rental Equipment",

        "employee_list": "Employee List",
        "absence_list": "Absence Overview",
        "problem_list": "Problem Overview",
        "rental_list": "Rental Overview",
        "archive": "Archive",
        "resolved_items": "Resolved items",

        "notes_input": "Manager free notes",
        "notes_input_text": "Write messy notes. The AI tries to detect absence, problems, equipment and risks automatically.",
        "analyze_notes": "Analyze notes",
        "notes_placeholder": "Example: Two employees are sick in the warehouse, the forklift is broken, and Anne looks stressed.",

        "load_demo": "Load demo data",
        "reset_all": "Reset everything",
        "scenario_normal": "Scenario: Normal day",
        "scenario_pressure": "Scenario: Pressure day",
        "scenario_critical": "Scenario: Critical day",
        "scenario_breakdown": "Scenario: Near breakdown",

        "starter_plan": "Starter",
        "pro_plan": "Pro",
        "elite_plan": "Elite",
        "per_month": "per month",

        "no_employees": "No employees yet.",
        "no_absence": "No active absence.",
        "no_problems": "No active problems.",
        "no_rentals": "No active rental equipment.",
        "no_archive": "No archived items yet.",
        "no_history": "No history yet.",
        "create_first": "Add employees and departments first so the AI can analyze the company.",

        "placeholder_company_name": "Example: AdminCut AI",
        "placeholder_company_type": "Example: Warehouse, production, office, kitchen",
        "placeholder_company_note": "Example: 24 employees across warehouse, office and production.",
        "placeholder_employee_name": "Example: Bo Hansen",
        "placeholder_department": "Example: Warehouse",
        "placeholder_team": "Example: Morning Shift",
        "placeholder_position": "Example: Warehouse Worker",
        "placeholder_reason": "Example: Sick leave, child sick, stress",
        "placeholder_problem": "Example: Too few people in warehouse",
        "placeholder_owner": "Example: Maria Jensen",
        "placeholder_description": "Write what the problem is and what management should know",
        "placeholder_equipment_name": "Example: Trailer, company car, key card",
        "placeholder_equipment_type": "Example: Trailer, vehicle, machine",
        "placeholder_borrowed_by": "Example: Warehouse or Daniel Olsen",

        "lang_da": "Dansk",
        "lang_en": "English"
    }
}


# ============================================================
# CORE HELPERS
# ============================================================

def tr(settings, key):
    lang = settings.get("language", "da")
    return TEXTS.get(lang, TEXTS["da"]).get(key, key)


def esc(value):
    return html.escape(str(value))


def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def today_str():
    return datetime.now().strftime("%Y-%m-%d")


def safe_int(value, default_value=0):
    try:
        return int(value)
    except Exception:
        return default_value


def read_json(path, fallback):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return fallback


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# === DEL 2 AF 6 SKAL SÆTTES IND HER NEDENUNDER ===
# V45 ADMINCUT AI ELITE
# DEL 2 AF 6
# app.py


# ============================================================
# FILE ACCESS
# ============================================================

def ensure_files():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(SETTINGS_FILE):
        write_json(SETTINGS_FILE, DEFAULT_SETTINGS)

    if not os.path.exists(EMPLOYEES_FILE):
        write_json(EMPLOYEES_FILE, [])

    if not os.path.exists(ABSENCE_FILE):
        write_json(ABSENCE_FILE, [])

    if not os.path.exists(PROBLEMS_FILE):
        write_json(PROBLEMS_FILE, [])

    if not os.path.exists(RENTALS_FILE):
        write_json(RENTALS_FILE, [])

    if not os.path.exists(AI_HISTORY_FILE):
        write_json(AI_HISTORY_FILE, [])

    if not os.path.exists(ARCHIVE_FILE):
        write_json(ARCHIVE_FILE, [])


def load_settings():
    data = read_json(SETTINGS_FILE, DEFAULT_SETTINGS)
    merged = DEFAULT_SETTINGS.copy()
    merged.update(data)
    return merged


def save_settings(data):
    write_json(SETTINGS_FILE, data)


def load_employees():
    return read_json(EMPLOYEES_FILE, [])


def save_employees(data):
    write_json(EMPLOYEES_FILE, data)


def load_absence():
    return read_json(ABSENCE_FILE, [])


def save_absence(data):
    write_json(ABSENCE_FILE, data)


def load_problems():
    return read_json(PROBLEMS_FILE, [])


def save_problems(data):
    write_json(PROBLEMS_FILE, data)


def load_rentals():
    return read_json(RENTALS_FILE, [])


def save_rentals(data):
    write_json(RENTALS_FILE, data)


def load_ai_history():
    return read_json(AI_HISTORY_FILE, [])


def save_ai_history(data):
    write_json(AI_HISTORY_FILE, data)


def load_archive():
    return read_json(ARCHIVE_FILE, [])


def save_archive(data):
    write_json(ARCHIVE_FILE, data)


def archive_record(record_type, record):
    archive = load_archive()

    archive.insert(0, {
        "id": str(uuid.uuid4()),
        "type": record_type,
        "time": now_str(),
        "data": record
    })

    save_archive(archive)


def add_history(title, text):
    history = load_ai_history()

    history.insert(0, {
        "id": str(uuid.uuid4()),
        "time": now_str(),
        "title": title,
        "text": text
    })

    save_ai_history(history[:100])


# ============================================================
# DEMO DATA
# ============================================================

def install_demo_data():
    employees = [
        {
            "id": str(uuid.uuid4()),
            "name": "Anne Jensen",
            "department": "Kontor",
            "team": "Administration",
            "position": "Koordinator",
            "hours": "37"
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Bo Nielsen",
            "department": "Lager",
            "team": "Morgenhold",
            "position": "Lagermedarbejder",
            "hours": "37"
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Camilla Hansen",
            "department": "Produktion",
            "team": "Aftenhold",
            "position": "Operatør",
            "hours": "37"
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Daniel Olsen",
            "department": "Lager",
            "team": "Morgenhold",
            "position": "Truckfører",
            "hours": "37"
        }
    ]

    absence = [
        {
            "id": str(uuid.uuid4()),
            "name": "Bo Nielsen",
            "department": "Lager",
            "reason": "Sygdom",
            "from_date": today_str(),
            "to_date": "",
            "resolved": False
        }
    ]

    problems = [
        {
            "id": str(uuid.uuid4()),
            "title": "For få medarbejdere på lager",
            "department": "Lager",
            "priority": "High",
            "owner": "Anne Jensen",
            "description": "Lageret er underbemandet efter sygdom.",
            "resolved": False
        }
    ]

    rentals = [
        {
            "id": str(uuid.uuid4()),
            "name": "Trailer 1",
            "equipment_type": "Trailer",
            "borrowed_by": "Daniel Olsen",
            "return_date": "",
            "status": "in_use",
            "resolved": False
        }
    ]

    save_employees(employees)
    save_absence(absence)
    save_problems(problems)
    save_rentals(rentals)
    save_ai_history([])
    save_archive([])


# ============================================================
# AI ANALYSIS
# ============================================================

def analyze_manager_notes(notes):
    text = notes.lower()

    result = {
        "absence": [],
        "problems": [],
        "equipment": [],
        "stress": False,
        "risk_points": 0
    }

    absence_words = [
        "syg", "sygemeldt", "barn syg", "fravær", "ikke mødt",
        "sick", "absence", "ill"
    ]

    problem_words = [
        "problem", "mangel", "kaos", "presset", "travlt",
        "forsinket", "stop", "stoppet", "kritisk",
        "stress", "broken", "issue", "delay"
    ]

    equipment_words = [
        "truck", "bil", "trailer", "maskine", "nøglekort",
        "printer", "computer", "forklift", "machine", "vehicle"
    ]

    for word in absence_words:
        if word in text:
            result["absence"].append(notes[:120])
            result["risk_points"] += 15
            break

    for word in problem_words:
        if word in text:
            result["problems"].append(notes[:120])
            result["risk_points"] += 20
            break

    for word in equipment_words:
        if word in text:
            result["equipment"].append(notes[:120])
            result["risk_points"] += 10
            break

    if "stress" in text or "presset" in text or "overarbejde" in text:
        result["stress"] = True
        result["risk_points"] += 20

    return result


def calculate_ai_status():
    employees = load_employees()
    absence = load_absence()
    problems = load_problems()
    rentals = load_rentals()

    employee_count = len(employees)
    absence_count = len(absence)
    problem_count = len(problems)

    broken_equipment = 0
    for rental in rentals:
        if rental.get("status") == "broken":
            broken_equipment += 1

    score = 100

    score -= absence_count * 10
    score -= problem_count * 12
    score -= broken_equipment * 8

    if employee_count <= 3 and absence_count >= 1:
        score -= 10

    if problem_count >= 3:
        score -= 10

    if score < 0:
        score = 0

    if score >= 80:
        state = "stable"
        state_text = "risk_stable"
        trend = "trend_flat"
        color = COLOR_GREEN
        action = "Fortsæt normal drift og følg udviklingen."
        prediction = "Virksomheden ser stabil ud de næste dage."
    elif score >= 60:
        state = "warning"
        state_text = "risk_pressure"
        trend = "trend_up"
        color = COLOR_YELLOW
        action = "Omfordel medarbejdere og reager hurtigt på fravær."
        prediction = "Der er risiko for ekstra pres indenfor 1-3 dage."
    elif score >= 40:
        state = "critical"
        state_text = "risk_high"
        trend = "trend_up"
        color = COLOR_ORANGE
        action = "Ledelsen bør handle straks og prioritere de vigtigste problemer."
        prediction = "Flere problemer kan opstå meget hurtigt."
    else:
        state = "danger"
        state_text = "risk_breakdown"
        trend = "trend_up"
        color = COLOR_RED
        action = "Risiko for driftsstop. Der skal handles nu."
        prediction = "Der er stor sandsynlighed for sammenbrud eller kaos."

    return {
        "score": score,
        "state": state,
        "state_text": state_text,
        "trend": trend,
        "color": color,
        "action": action,
        "prediction": prediction,
        "employees": employee_count,
        "absence": absence_count,
        "problems": problem_count,
        "rentals": len(rentals)
    }


# ============================================================
# HTML CORE
# ============================================================

def page_start(title):
    return f"""
<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>

<style>
* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}}

body {{
    background: {COLOR_BG};
    color: {COLOR_TEXT};
    font-family: Arial, sans-serif;
}}

.wrapper {{
    display: flex;
    min-height: 100vh;
}}

.sidebar {{
    width: 260px;
    background: {COLOR_BG_2};
    border-right: 2px solid {COLOR_BORDER};
    padding: 24px;
}}

.logo {{
    color: {COLOR_GOLD};
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 10px;
}}

.subtitle {{
    color: {COLOR_MUTED};
    font-size: 13px;
    line-height: 1.4;
    margin-bottom: 28px;
}}

.menu a {{
    display: block;
    background: {COLOR_PANEL};
    color: {COLOR_TEXT};
    text-decoration: none;
    padding: 14px 16px;
    margin-bottom: 12px;
    border-radius: 12px;
    border: 1px solid transparent;
    transition: 0.15s;
}}

.menu a:hover {{
    border-color: {COLOR_GOLD};
    background: {COLOR_CARD};
}}

.main {{
    flex: 1;
    padding: 30px;
}}

.panel {{
    background: {COLOR_PANEL};
    border: 1px solid {COLOR_BORDER};
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 24px;
}}

.cards {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
}}

.card {{
    background: {COLOR_CARD};
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 18px;
}}

.metric {{
    font-size: 36px;
    font-weight: bold;
    margin-top: 8px;
}}

.small {{
    color: {COLOR_MUTED};
    font-size: 13px;
}}

h1 {{
    color: {COLOR_GOLD_STRONG};
    margin-bottom: 18px;
}}

h2 {{
    color: {COLOR_GOLD};
    margin-bottom: 14px;
}}

input, textarea, select {{
    width: 100%;
    background: #222933;
    color: white;
    border: 1px solid #58606a;
    border-radius: 12px;
    padding: 12px;
    margin-top: 8px;
    margin-bottom: 16px;
}}

textarea {{
    min-height: 140px;
    resize: vertical;
}}

button {{
    background: {COLOR_GOLD};
    color: black;
    border: none;
    border-radius: 12px;
    padding: 12px 18px;
    font-weight: bold;
    cursor: pointer;
}}

button:hover {{
    background: {COLOR_GOLD_STRONG};
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th, td {{
    text-align: left;
    padding: 12px;
    border-bottom: 1px solid rgba(255,255,255,0.08);
}}

.badge {{
    display: inline-block;
    padding: 6px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: bold;
}}

.badge-green {{
    background: rgba(94,211,123,0.18);
    color: {COLOR_GREEN};
}}

.badge-yellow {{
    background: rgba(242,194,79,0.18);
    color: {COLOR_YELLOW};
}}

.badge-orange {{
    background: rgba(255,155,71,0.18);
    color: {COLOR_ORANGE};
}}

.badge-red {{
    background: rgba(255,99,99,0.18);
    color: {COLOR_RED};
}}

.action-link {{
    color: {COLOR_GOLD};
    text-decoration: none;
    font-weight: bold;
}}

.action-link:hover {{
    text-decoration: underline;
}}

@media (max-width: 900px) {{
    .wrapper {{
        flex-direction: column;
    }}

    .sidebar {{
        width: 100%;
        border-right: none;
        border-bottom: 2px solid {COLOR_BORDER};
    }}
}}
</style>
</head>
<body>
<div class="wrapper">
"""


def page_end():
    return """
</div>
</body>
</html>
"""


# === DEL 3 AF 6 SKAL SÆTTES IND HER NEDENUNDER ===
# V45 ADMINCUT AI ELITE
# DEL 3 AF 6
# app.py


# ============================================================
# NAVIGATION
# ============================================================

def sidebar(settings):
    return f"""
<div class="sidebar">
    <div class="logo">QWANTI</div>
    <div class="subtitle">{tr(settings, "subtitle")}</div>

    <div class="menu">
        <a href="/">{tr(settings, "dashboard")}</a>
        <a href="/company">{tr(settings, "company")}</a>
        <a href="/employees">{tr(settings, "employees")}</a>
        <a href="/absence">{tr(settings, "absence")}</a>
        <a href="/problems">{tr(settings, "problems")}</a>
        <a href="/rentals">{tr(settings, "rentals")}</a>
        <a href="/analysis">{tr(settings, "analysis")}</a>
        <a href="/history">{tr(settings, "history")}</a>
        <a href="/test">{tr(settings, "test")}</a>
        <a href="/plans">{tr(settings, "plans")}</a>
    </div>
</div>
"""


# ============================================================
# DASHBOARD
# ============================================================

def dashboard_page():
    settings = load_settings()
    ai = calculate_ai_status()

    page = page_start(tr(settings, "dashboard"))
    page += sidebar(settings)

    badge_class = "badge-green"
    if ai["state"] == "warning":
        badge_class = "badge-yellow"
    elif ai["state"] == "critical":
        badge_class = "badge-orange"
    elif ai["state"] == "danger":
        badge_class = "badge-red"

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{esc(settings.get("company_name", ""))}</h1>
        <p class="small">{esc(settings.get("company_type", ""))}</p>
        <p style="margin-top:14px;">{esc(settings.get("company_note", ""))}</p>
    </div>

    <div class="cards">
        <div class="card">
            <div class="small">{tr(settings, "score")}</div>
            <div class="metric" style="color:{ai['color']};">{ai['score']}%</div>
        </div>

        <div class="card">
            <div class="small">{tr(settings, "employees_total")}</div>
            <div class="metric">{ai['employees']}</div>
        </div>

        <div class="card">
            <div class="small">{tr(settings, "absence")}</div>
            <div class="metric">{ai['absence']}</div>
        </div>

        <div class="card">
            <div class="small">{tr(settings, "problem_total")}</div>
            <div class="metric">{ai['problems']}</div>
        </div>
    </div>

    <div class="panel" style="margin-top:24px;">
        <h2>{tr(settings, "manager_report")}</h2>

        <p class="small" style="margin-bottom:16px;">
            {tr(settings, "manager_report_text")}
        </p>

        <p>
            <span class="badge {badge_class}">
                {tr(settings, ai["state_text"])}
            </span>
        </p>

        <p style="margin-top:20px;">
            <strong>{tr(settings, "prediction")}:</strong><br>
            {esc(ai["prediction"])}
        </p>

        <p style="margin-top:20px;">
            <strong>{tr(settings, "best_action")}:</strong><br>
            {esc(ai["action"])}
        </p>
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# COMPANY PAGE
# ============================================================

def company_page():
    settings = load_settings()

    page = page_start(tr(settings, "company"))
    page += sidebar(settings)

    page += f"""
<div class="main">
    <div class="panel">
        <h1>{tr(settings, "company")}</h1>

        <form method="POST" action="/save_company">

            <label>{tr(settings, "company_name")}</label>
            <input
                type="text"
                name="company_name"
                value="{esc(settings.get('company_name', ''))}"
                placeholder="{tr(settings, 'placeholder_company_name')}">

            <label>{tr(settings, "company_type")}</label>
            <input
                type="text"
                name="company_type"
                value="{esc(settings.get('company_type', ''))}"
                placeholder="{tr(settings, 'placeholder_company_type')}">

            <label>{tr(settings, "company_note")}</label>
            <textarea
                name="company_note"
                placeholder="{tr(settings, 'placeholder_company_note')}">{esc(settings.get('company_note', ''))}</textarea>

            <label>{tr(settings, "language")}</label>
            <select name="language">
                <option value="da" {"selected" if settings.get("language") == "da" else ""}>
                    {tr(settings, "lang_da")}
                </option>
                <option value="en" {"selected" if settings.get("language") == "en" else ""}>
                    {tr(settings, "lang_en")}
                </option>
            </select>

            <label>{tr(settings, "stress_sensitivity")}</label>
            <select name="stress_sensitivity">
                <option value="low" {"selected" if settings.get("stress_sensitivity") == "low" else ""}>Low</option>
                <option value="normal" {"selected" if settings.get("stress_sensitivity") == "normal" else ""}>Normal</option>
                <option value="high" {"selected" if settings.get("stress_sensitivity") == "high" else ""}>High</option>
            </select>

            <button type="submit">{tr(settings, "save")}</button>
        </form>
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# EMPLOYEES PAGE
# ============================================================

def employees_page():
    settings = load_settings()
    employees = load_employees()

    page = page_start(tr(settings, "employees"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "add_employee")}</h1>

        <form method="POST" action="/save_employee">

            <input
                name="name"
                placeholder="{tr(settings, 'placeholder_employee_name')}">

            <input
                name="department"
                placeholder="{tr(settings, 'placeholder_department')}">

            <input
                name="team"
                placeholder="{tr(settings, 'placeholder_team')}">

            <input
                name="position"
                placeholder="{tr(settings, 'placeholder_position')}">

            <input
                name="hours"
                placeholder="37">

            <button type="submit">{tr(settings, "save")}</button>
        </form>
    </div>

    <div class="panel">
        <h2>{tr(settings, "employee_list")}</h2>
"""

    if not employees:
        page += f"""
        <p class="small">{tr(settings, "no_employees")}</p>
"""
    else:
        page += """
        <table>
            <tr>
                <th>Navn</th>
                <th>Afdeling</th>
                <th>Team</th>
                <th>Stilling</th>
                <th>Timer</th>
            </tr>
"""
        for employee in employees:
            page += f"""
            <tr>
                <td>{esc(employee.get("name", ""))}</td>
                <td>{esc(employee.get("department", ""))}</td>
                <td>{esc(employee.get("team", ""))}</td>
                <td>{esc(employee.get("position", ""))}</td>
                <td>{esc(employee.get("hours", ""))}</td>
            </tr>
"""

        page += """
        </table>
"""

    page += """
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# ABSENCE PAGE
# ============================================================

def absence_page():
    settings = load_settings()
    absence = load_absence()

    page = page_start(tr(settings, "absence"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "register_absence")}</h1>

        <form method="POST" action="/save_absence">

            <input name="name" placeholder="{tr(settings, 'placeholder_employee_name')}">
            <input name="department" placeholder="{tr(settings, 'placeholder_department')}">
            <input name="reason" placeholder="{tr(settings, 'placeholder_reason')}">

            <label>{tr(settings, "from_date")}</label>
            <input type="date" name="from_date">

            <label>{tr(settings, "to_date")}</label>
            <input type="date" name="to_date">

            <button type="submit">{tr(settings, "save")}</button>
        </form>
    </div>

    <div class="panel">
        <h2>{tr(settings, "absence_list")}</h2>
"""

    if not absence:
        page += f'<p class="small">{tr(settings, "no_absence")}</p>'
    else:
        page += """
<table>
<tr>
    <th>Navn</th>
    <th>Afdeling</th>
    <th>Årsag</th>
    <th>Fra</th>
    <th>Til</th>
    <th></th>
</tr>
"""
        for item in absence:
            page += f"""
<tr>
    <td>{esc(item.get("name", ""))}</td>
    <td>{esc(item.get("department", ""))}</td>
    <td>{esc(item.get("reason", ""))}</td>
    <td>{esc(item.get("from_date", ""))}</td>
    <td>{esc(item.get("to_date", ""))}</td>
    <td>
        <form method="POST" action="/resolve_absence?id={esc(item.get('id', ''))}">
            <button type="submit">{tr(settings, "resolve")}</button>
        </form>
    </td>
</tr>
"""

        page += "</table>"

    page += """
    </div>
</div>
"""
    page += page_end()
    return page


# === DEL 4 AF 6 SKAL SÆTTES IND HER NEDENUNDER ===
# V45 ADMINCUT AI ELITE
# DEL 4 AF 6
# app.py


# ============================================================
# PROBLEMS PAGE
# ============================================================

def problems_page():
    settings = load_settings()
    problems = load_problems()

    page = page_start(tr(settings, "problems"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "add_problem")}</h1>

        <form method="POST" action="/save_problem">

            <input
                name="title"
                placeholder="{tr(settings, 'placeholder_problem')}">

            <input
                name="department"
                placeholder="{tr(settings, 'placeholder_department')}">

            <input
                name="owner"
                placeholder="{tr(settings, 'placeholder_owner')}">

            <select name="priority">
                <option value="Low">Low</option>
                <option value="Medium">Medium</option>
                <option value="High">High</option>
                <option value="Critical">Critical</option>
            </select>

            <textarea
                name="description"
                placeholder="{tr(settings, 'placeholder_description')}"></textarea>

            <button type="submit">{tr(settings, "save")}</button>
        </form>
    </div>

    <div class="panel">
        <h2>{tr(settings, "problem_list")}</h2>
"""

    if not problems:
        page += f'<p class="small">{tr(settings, "no_problems")}</p>'
    else:
        page += """
<table>
<tr>
    <th>Titel</th>
    <th>Afdeling</th>
    <th>Prioritet</th>
    <th>Ansvarlig</th>
    <th>Beskrivelse</th>
    <th></th>
</tr>
"""
        for item in problems:
            if item.get("resolved", False):
                continue

            badge_class = "badge-green"
            priority = item.get("priority", "Low")

            if priority == "Medium":
                badge_class = "badge-yellow"
            elif priority == "High":
                badge_class = "badge-orange"
            elif priority == "Critical":
                badge_class = "badge-red"

            page += f"""
<tr>
    <td>{esc(item.get("title", ""))}</td>
    <td>{esc(item.get("department", ""))}</td>
    <td><span class="badge {badge_class}">{esc(priority)}</span></td>
    <td>{esc(item.get("owner", ""))}</td>
    <td>{esc(item.get("description", ""))}</td>
    <td>
        <form method="POST" action="/resolve_problem?id={esc(item.get('id', ''))}">
            <button type="submit">{tr(settings, "resolve")}</button>
        </form>
    </td>
</tr>
"""

        page += "</table>"

    page += """
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# RENTALS PAGE
# ============================================================

def rentals_page():
    settings = load_settings()
    rentals = load_rentals()

    page = page_start(tr(settings, "rentals"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "add_rental")}</h1>

        <form method="POST" action="/save_rental">

            <input
                name="name"
                placeholder="{tr(settings, 'placeholder_equipment_name')}">

            <input
                name="equipment_type"
                placeholder="{tr(settings, 'placeholder_equipment_type')}">

            <input
                name="borrowed_by"
                placeholder="{tr(settings, 'placeholder_borrowed_by')}">

            <input
                type="date"
                name="return_date">

            <select name="status">
                <option value="in_use">in_use</option>
                <option value="broken">broken</option>
                <option value="missing">missing</option>
            </select>

            <button type="submit">{tr(settings, "save")}</button>
        </form>
    </div>

    <div class="panel">
        <h2>{tr(settings, "rental_list")}</h2>
"""

    if not rentals:
        page += f'<p class="small">{tr(settings, "no_rentals")}</p>'
    else:
        page += """
<table>
<tr>
    <th>Udstyr</th>
    <th>Type</th>
    <th>Lånt af</th>
    <th>Tilbage</th>
    <th>Status</th>
    <th></th>
</tr>
"""
        for item in rentals:
            if item.get("resolved", False):
                continue

            status = item.get("status", "in_use")
            badge_class = "badge-yellow"

            if status == "broken":
                badge_class = "badge-red"
            elif status == "missing":
                badge_class = "badge-orange"

            page += f"""
<tr>
    <td>{esc(item.get("name", ""))}</td>
    <td>{esc(item.get("equipment_type", ""))}</td>
    <td>{esc(item.get("borrowed_by", ""))}</td>
    <td>{esc(item.get("return_date", ""))}</td>
    <td><span class="badge {badge_class}">{esc(status)}</span></td>
    <td>
        <form method="POST" action="/resolve_rental?id={esc(item.get('id', ''))}">
            <button type="submit">{tr(settings, "resolve")}</button>
        </form>
    </td>
</tr>
"""

        page += "</table>"

    page += """
    </div>
</div>
"""
    page += page_end()
    return page


# === DEL 5 AF 6 SKAL SÆTTES IND HER NEDENUNDER ===
# V45 ADMINCUT AI ELITE
# DEL 5 AF 6
# app.py


# ============================================================
# ANALYSIS PAGE
# ============================================================

def analysis_page():
    settings = load_settings()
    ai = calculate_ai_status()

    page = page_start(tr(settings, "analysis"))
    page += sidebar(settings)

    badge_class = "badge-green"
    if ai["state"] == "warning":
        badge_class = "badge-yellow"
    elif ai["state"] == "critical":
        badge_class = "badge-orange"
    elif ai["state"] == "danger":
        badge_class = "badge-red"

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "analysis")}</h1>

        <p>
            <span class="badge {badge_class}">
                {tr(settings, ai["state_text"])}
            </span>
        </p>

        <p style="margin-top:18px;">
            <strong>{tr(settings, "prediction")}:</strong><br>
            {esc(ai["prediction"])}
        </p>

        <p style="margin-top:18px;">
            <strong>{tr(settings, "best_action")}:</strong><br>
            {esc(ai["action"])}
        </p>
    </div>

    <div class="panel">
        <h2>{tr(settings, "notes_input")}</h2>
        <p class="small" style="margin-bottom:14px;">
            {tr(settings, "notes_input_text")}
        </p>

        <form method="POST" action="/analyze_notes">
            <textarea
                name="notes"
                placeholder="{tr(settings, 'notes_placeholder')}"></textarea>

            <button type="submit">{tr(settings, "analyze_notes")}</button>
        </form>
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# HISTORY PAGE
# ============================================================

def history_page():
    settings = load_settings()
    history = load_ai_history()
    archive = load_archive()

    page = page_start(tr(settings, "history"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "history")}</h1>
"""

    if not history:
        page += f'<p class="small">{tr(settings, "no_history")}</p>'
    else:
        page += """
<table>
<tr>
    <th>Tid</th>
    <th>Titel</th>
    <th>Besked</th>
</tr>
"""
        for item in history:
            page += f"""
<tr>
    <td>{esc(item.get("time", ""))}</td>
    <td>{esc(item.get("title", ""))}</td>
    <td>{esc(item.get("text", ""))}</td>
</tr>
"""
        page += "</table>"

    page += f"""
    </div>

    <div class="panel">
        <h2>{tr(settings, "archive")}</h2>
"""

    if not archive:
        page += f'<p class="small">{tr(settings, "no_archive")}</p>'
    else:
        page += """
<table>
<tr>
    <th>Tid</th>
    <th>Type</th>
    <th>Data</th>
</tr>
"""
        for item in archive:
            page += f"""
<tr>
    <td>{esc(item.get("time", ""))}</td>
    <td>{esc(item.get("type", ""))}</td>
    <td>{esc(item.get("data", ""))}</td>
</tr>
"""
        page += "</table>"

    page += """
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# TEST PAGE
# ============================================================

def test_page():
    settings = load_settings()

    page = page_start(tr(settings, "test"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "test")}</h1>
        <p class="small" style="margin-bottom:18px;">
            Her kan du indlæse testdata og scenarier.
        </p>

        <div style="display:flex; flex-wrap:wrap; gap:12px;">
            <form method="POST" action="/load_demo">
                <button type="submit">{tr(settings, "load_demo")}</button>
            </form>

            <form method="POST" action="/scenario_normal">
                <button type="submit">{tr(settings, "scenario_normal")}</button>
            </form>

            <form method="POST" action="/scenario_pressure">
                <button type="submit">{tr(settings, "scenario_pressure")}</button>
            </form>

            <form method="POST" action="/scenario_critical">
                <button type="submit">{tr(settings, "scenario_critical")}</button>
            </form>

            <form method="POST" action="/scenario_breakdown">
                <button type="submit">{tr(settings, "scenario_breakdown")}</button>
            </form>

            <form method="POST" action="/reset_all">
                <button type="submit">{tr(settings, "reset_all")}</button>
            </form>
        </div>
    </div>
</div>
"""
    page += page_end()
    return page


# ============================================================
# PLANS PAGE
# ============================================================

def plans_page():
    settings = load_settings()

    page = page_start(tr(settings, "plans"))
    page += sidebar(settings)

    page += f"""
<div class="main">

    <div class="panel">
        <h1>{tr(settings, "plans")}</h1>
        <p class="small" style="margin-bottom:18px;">
            Demo af kommende abonnementsstruktur.
        </p>

        <div class="cards">
            <div class="card">
                <div class="small">{tr(settings, "starter_plan")}</div>
                <div class="metric">199 kr</div>
                <p style="margin-top:10px;">{tr(settings, "per_month")}</p>
            </div>

            <div class="card">
                <div class="small">{tr(settings, "pro_plan")}</div>
                <div class="metric">399 kr</div>
                <p style="margin-top:10px;">{tr(settings, "per_month")}</p>
            </div>

            <div class="card">
                <div class="small">{tr(settings, "elite_plan")}</div>
                <div class="metric">799 kr</div>
                <p style="margin-top:10px;">{tr(settings, "per_month")}</p>
            </div>
        </div>
    </div>
</div>
"""
    page += page_end()
    return page


# === DEL 6 AF 6 SKAL SÆTTES IND HER NEDENUNDER ===
# V45 ADMINCUT AI ELITE
# DEL 6 AF 6
# app.py


# ============================================================
# REQUEST HANDLER
# ============================================================

class AdminCutHandler(BaseHTTPRequestHandler):

    def redirect(self, target):
        self.send_response(302)
        self.send_header("Location", target)
        self.end_headers()

    def send_html(self, content):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))

    def read_post_data(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8")
        return parse_qs(raw)

    def do_GET(self):
        ensure_files()

        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/":
            return self.send_html(dashboard_page())

        if path == "/company":
            return self.send_html(company_page())

        if path == "/employees":
            return self.send_html(employees_page())

        if path == "/absence":
            return self.send_html(absence_page())

        if path == "/problems":
            return self.send_html(problems_page())

        if path == "/rentals":
            return self.send_html(rentals_page())

        if path == "/analysis":
            return self.send_html(analysis_page())

        if path == "/history":
            return self.send_html(history_page())

        if path == "/test":
            return self.send_html(test_page())

        if path == "/plans":
            return self.send_html(plans_page())

        settings = load_settings()
        content = page_start("404")
        content += sidebar(settings)
        content += """
<div class="main">
    <div class="panel">
        <h1>404</h1>
        <p class="small">Siden findes ikke.</p>
    </div>
</div>
"""
        content += page_end()
        return self.send_html(content)

    def do_POST(self):
        ensure_files()

        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)
        data = self.read_post_data()

        if path == "/save_company":
            settings = load_settings()
            settings["company_name"] = data.get("company_name", [""])[0]
            settings["company_type"] = data.get("company_type", [""])[0]
            settings["company_note"] = data.get("company_note", [""])[0]
            settings["language"] = data.get("language", ["da"])[0]
            settings["stress_sensitivity"] = data.get("stress_sensitivity", ["normal"])[0]
            save_settings(settings)

            add_history("Firmaopsætning opdateret", "Firmaindstillinger blev gemt.")
            return self.redirect("/company")

        if path == "/save_employee":
            employees = load_employees()
            employees.append({
                "id": str(uuid.uuid4()),
                "name": data.get("name", [""])[0],
                "department": data.get("department", [""])[0],
                "team": data.get("team", [""])[0],
                "position": data.get("position", [""])[0],
                "hours": data.get("hours", ["37"])[0]
            })
            save_employees(employees)

            add_history("Ny medarbejder", f"Medarbejder gemt: {data.get('name', [''])[0]}")
            return self.redirect("/employees")

        if path == "/save_absence":
            absence = load_absence()
            absence.append({
                "id": str(uuid.uuid4()),
                "name": data.get("name", [""])[0],
                "department": data.get("department", [""])[0],
                "reason": data.get("reason", [""])[0],
                "from_date": data.get("from_date", [""])[0],
                "to_date": data.get("to_date", [""])[0],
                "resolved": False
            })
            save_absence(absence)

            add_history("Fravær registreret", f"Fravær gemt for: {data.get('name', [''])[0]}")
            return self.redirect("/absence")

        if path == "/save_problem":
            problems = load_problems()
            problems.append({
                "id": str(uuid.uuid4()),
                "title": data.get("title", [""])[0],
                "department": data.get("department", [""])[0],
                "priority": data.get("priority", ["Low"])[0],
                "owner": data.get("owner", [""])[0],
                "description": data.get("description", [""])[0],
                "resolved": False
            })
            save_problems(problems)

            add_history("Problem oprettet", f"Problem gemt: {data.get('title', [''])[0]}")
            return self.redirect("/problems")

        if path == "/save_rental":
            rentals = load_rentals()
            rentals.append({
                "id": str(uuid.uuid4()),
                "name": data.get("name", [""])[0],
                "equipment_type": data.get("equipment_type", [""])[0],
                "borrowed_by": data.get("borrowed_by", [""])[0],
                "return_date": data.get("return_date", [""])[0],
                "status": data.get("status", ["in_use"])[0],
                "resolved": False
            })
            save_rentals(rentals)

            add_history("Lejeudstyr gemt", f"Udstyr gemt: {data.get('name', [''])[0]}")
            return self.redirect("/rentals")

        if path == "/resolve_absence":
            item_id = query.get("id", [""])[0]
            items = load_absence()

            for item in items:
                if item.get("id") == item_id:
                    item["resolved"] = True
                    archive_record("absence", item)
                    add_history("Fravær løst", f"Fravær markeret som løst: {item.get('name', '')}")

            save_absence(items)
            return self.redirect("/absence")

        if path == "/resolve_problem":
            item_id = query.get("id", [""])[0]
            items = load_problems()

            for item in items:
                if item.get("id") == item_id:
                    item["resolved"] = True
                    archive_record("problem", item)
                    add_history("Problem løst", f"Problem markeret som løst: {item.get('title', '')}")

            save_problems(items)
            return self.redirect("/problems")

        if path == "/resolve_rental":
            item_id = query.get("id", [""])[0]
            items = load_rentals()

            for item in items:
                if item.get("id") == item_id:
                    item["resolved"] = True
                    archive_record("rental", item)
                    add_history("Udstyr løst", f"Udstyr markeret som løst: {item.get('name', '')}")

            save_rentals(items)
            return self.redirect("/rentals")

        if path == "/analyze_notes":
            notes = data.get("notes", [""])[0].strip()
            result = analyze_manager_notes(notes)

            if result["absence"]:
                absence = load_absence()
                absence.append({
                    "id": str(uuid.uuid4()),
                    "name": "AI-notat",
                    "department": "Ukendt",
                    "reason": result["absence"][0],
                    "from_date": today_str(),
                    "to_date": "",
                    "resolved": False
                })
                save_absence(absence)

            if result["problems"]:
                problems = load_problems()
                problems.append({
                    "id": str(uuid.uuid4()),
                    "title": result["problems"][0],
                    "department": "Ukendt",
                    "priority": "Medium",
                    "owner": "AI",
                    "description": notes[:400],
                    "resolved": False
                })
                save_problems(problems)

            if result["equipment"]:
                rentals = load_rentals()
                rentals.append({
                    "id": str(uuid.uuid4()),
                    "name": "AI-opdaget udstyr",
                    "equipment_type": "Ukendt",
                    "borrowed_by": "Ukendt",
                    "return_date": "",
                    "status": "broken",
                    "resolved": False
                })
                save_rentals(rentals)

            if result["stress"]:
                add_history("AI-noter analyseret", "AI fandt tegn på stress eller overbelastning i chefens noter.")
            else:
                add_history("AI-noter analyseret", "Chefens noter blev analyseret af AI.")

            return self.redirect("/analysis")

        if path == "/load_demo":
            install_demo_data()
            add_history("Demo-data", "Demo-data blev indlæst.")
            return self.redirect("/")

        if path == "/scenario_normal":
            save_employees([
                {
                    "id": str(uuid.uuid4()),
                    "name": "Anne Jensen",
                    "department": "Kontor",
                    "team": "Administration",
                    "position": "Koordinator",
                    "hours": "37"
                },
                {
                    "id": str(uuid.uuid4()),
                    "name": "Bo Nielsen",
                    "department": "Lager",
                    "team": "Morgenhold",
                    "position": "Lagermedarbejder",
                    "hours": "37"
                }
            ])
            save_absence([])
            save_problems([])
            save_rentals([])
            save_ai_history([])
            save_archive([])
            add_history("Scenario", "Normal dag blev indlæst.")
            return self.redirect("/")

        if path == "/scenario_pressure":
            install_demo_data()

            problems = load_problems()
            problems.append({
                "id": str(uuid.uuid4()),
                "title": "Ekstra travlhed i produktion",
                "department": "Produktion",
                "priority": "Medium",
                "owner": "Camilla Hansen",
                "description": "Produktionen oplever stigende pres og forsinkelser.",
                "resolved": False
            })
            save_problems(problems)

            add_history("Scenario", "Presset dag blev indlæst.")
            return self.redirect("/")

        if path == "/scenario_critical":
            install_demo_data()

            problems = load_problems()
            problems.append({
                "id": str(uuid.uuid4()),
                "title": "Truck ude af drift",
                "department": "Lager",
                "priority": "Critical",
                "owner": "Daniel Olsen",
                "description": "En vigtig truck er ude af drift.",
                "resolved": False
            })
            save_problems(problems)

            rentals = load_rentals()
            rentals.append({
                "id": str(uuid.uuid4()),
                "name": "Truck 2",
                "equipment_type": "Truck",
                "borrowed_by": "Lager",
                "return_date": "",
                "status": "broken",
                "resolved": False
            })
            save_rentals(rentals)

            add_history("Scenario", "Kritisk dag blev indlæst.")
            return self.redirect("/")

        if path == "/scenario_breakdown":
            install_demo_data()

            absence = load_absence()
            absence.append({
                "id": str(uuid.uuid4()),
                "name": "Daniel Olsen",
                "department": "Lager",
                "reason": "Akut sygdom",
                "from_date": today_str(),
                "to_date": "",
                "resolved": False
            })
            save_absence(absence)

            problems = load_problems()
            problems.append({
                "id": str(uuid.uuid4()),
                "title": "Produktion står stille",
                "department": "Produktion",
                "priority": "Critical",
                "owner": "Camilla Hansen",
                "description": "Produktion er tæt på stop efter flere fejl og manglende bemanding.",
                "resolved": False
            })
            save_problems(problems)

            rentals = load_rentals()
            rentals.append({
                "id": str(uuid.uuid4()),
                "name": "Hovedmaskine",
                "equipment_type": "Maskine",
                "borrowed_by": "Produktion",
                "return_date": "",
                "status": "broken",
                "resolved": False
            })
            save_rentals(rentals)

            add_history("Scenario", "Næsten sammenbrud blev indlæst.")
            return self.redirect("/")

        if path == "/reset_all":
            save_employees([])
            save_absence([])
            save_problems([])
            save_rentals([])
            save_ai_history([])
            save_archive([])
            add_history("System nulstillet", "Alle data blev nulstillet.")
            return self.redirect("/")

        return self.redirect("/")


# ============================================================
# STARTUP
# ============================================================

def open_browser():
    webbrowser.open(f"http://{HOST}:{PORT}")


def run_server():
    ensure_files()

    server = HTTPServer((HOST, PORT), AdminCutHandler)

    print("")
    print("==========================================================")
    print("QWANTI ADMINCUT AI ELITE - V45")
    print("==========================================================")
    print(f"Adresse: http://{HOST}:{PORT}")
    print("Åbn browseren hvis den ikke åbner automatisk.")
    print("==========================================================")
    print("")

    threading.Timer(1.2, open_browser).start()
    server.serve_forever()


def main():
    run_server()


if __name__ == "__main__":
    main()
