<div align="center">

# 🌟 Smart Angana

### Intelligent Growth & Attendance Monitoring System for Anganwadi Centers

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Pandas](https://img.shields.io/badge/Pandas-Latest-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

*Empowering Anganwadi workers with a digital-first approach to child health and attendance management.*

</div>

---

## 📖 Overview

**Smart Angana** is a purpose-built web application designed to modernize operations at **Anganwadi childcare centers** — a critical part of India's Integrated Child Development Services (ICDS) programme. The system eliminates paper-based record-keeping by providing a centralized, digital platform for:

- 👶 **Child Registration** — Digital enrollment with validation and duplicate prevention
- 📈 **Growth Monitoring** — Automated BMI calculation with WHO-aligned health classification
- 📅 **Attendance Management** — Streamlined daily attendance marking with historical logs
- 📊 **Data Dashboard** — Unified, tabbed view of all records for quick insights

The application is built for simplicity and reliability — running entirely locally with zero cloud dependency, making it ideal for deployment even in low-connectivity environments.

---

## 🚀 Live Demo

> Run locally by following the [Quick Start](#-quick-start) guide below.

```
streamlit run app.py
```

Once launched, the app opens in your browser at `http://localhost:8501`

---

## 🛠️ Technology Stack

| Layer | Technology | Role |
|:---|:---|:---|
| **Frontend / UI** | [Streamlit](https://streamlit.io/) | Interactive web interface, routing, and all UI components |
| **Language** | [Python 3.8+](https://www.python.org/) | Core application logic and data processing |
| **Database** | [SQLite3](https://sqlite.org/) | Lightweight, embedded, zero-configuration relational database |
| **Data Layer** | [Pandas](https://pandas.pydata.org/) | SQL query results to DataFrames; displayed as interactive tables |
| **Data Models** | Python Dataclasses | Typed, structured internal data representation |

---

## 📂 Project Structure

```
smart_angana/
│
├── app.py              # 🏠 Entry point — routing, UI views, and application logic
├── db.py               # 🗄️  Database configuration, connection factory, and schema init
├── services.py         # ⚙️  Business logic — all CRUD operations and DB interactions
├── models.py           # 📦 Dataclass definitions for Child, GrowthRecord, Attendance
├── utils.py            # 🔧 Helper functions: BMI calculation, phone validation, categories
├── requirements.txt    # 📋 Python dependencies
├── smart_angana.db     # 💾 SQLite database (auto-generated on first run)
└── .gitignore          # 🚫 Ignored files
```

---

## ⚡ Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### 1. Clone the Repository

```bash
git clone https://github.com/THEJATHINA/Smart_Angana.git
cd Smart_Angana
```

### 2. (Recommended) Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the Application

```bash
streamlit run app.py
```

The app will open automatically in your default browser at **`http://localhost:8501`**. The SQLite database (`smart_angana.db`) is created automatically on the first run — **no setup required**.

---

## 💡 Features & Functionality

### 👶 1. Child Registration

Enroll new children into the Anganwadi center's digital registry.

| Field | Description | Validation |
|:---|:---|:---|
| Full Name | Child's complete name | Required, non-empty |
| Date of Birth | DOB picker (from 2010 to today) | Required |
| Gender | Male / Female / Other | Dropdown selection |
| Parent Phone | Guardian's contact number | 10–15 digits; supports `+` prefix |

> **Duplicate Prevention:** The system checks against existing `(name, date_of_birth)` pairs and rejects re-registrations.

---

### 📈 2. Growth Monitoring (BMI Tracking)

Record and automatically evaluate physical metrics for any registered child.

**BMI Calculation:**
```
BMI = weight (kg) / height (m)²
```

**Health Classification (WHO-aligned):**

| BMI Range | Category | Status |
|:---|:---|:---|
| < 18.5 | 🔴 Underweight | Nutritional support needed |
| 18.5 – 24.9 | 🟢 Normal | Healthy range |
| > 24.9 | 🟡 Overweight | Monitoring advised |

- Results are stored with a timestamp per child, enabling longitudinal health tracking.
- Historical growth data is viewable in the **Dashboard**.

---

### 📅 3. Attendance Management

Mark and persist daily attendance for all registered children.

- **Date Selector:** Choose any date up to and including today.
- **Checkbox Interface:** Each child is listed with a checkbox (defaulting to Present ✅).
- **Bulk Submission:** All records for the selected date are saved in a single transaction.
- **Status Values:** `Present` or `Absent`

---

### 📊 4. Data Dashboard

A tabbed, read-only view of all data in the system.

| Tab | Contents |
|:---|:---|
| **Children Directory** | ID, Name, DOB, Gender, Parent Phone |
| **Growth Records** | Child Name, Height, Weight, BMI, Category, Date |
| **Attendance Logs** | Child Name, Date, Status — sorted by most recent |

All tables are rendered as interactive Streamlit DataFrames (sortable, searchable, scrollable).

---

## 🗄️ Database Schema

The database is initialized automatically via `db.py → init_db()` on the first application startup.

```sql
-- Table 1: Registered children
CREATE TABLE IF NOT EXISTS children (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,
    dob          TEXT    NOT NULL,
    gender       TEXT    NOT NULL,
    parent_phone TEXT    NOT NULL
);

-- Table 2: Growth records linked to children
CREATE TABLE IF NOT EXISTS growth_records (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    child_id  INTEGER NOT NULL REFERENCES children(id),
    height    REAL    NOT NULL,   -- in centimeters
    weight    REAL    NOT NULL,   -- in kilograms
    bmi       REAL    NOT NULL,   -- calculated, rounded to 2 decimal places
    date      TEXT    NOT NULL
);

-- Table 3: Attendance records linked to children
CREATE TABLE IF NOT EXISTS attendance (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    child_id  INTEGER NOT NULL REFERENCES children(id),
    date      TEXT    NOT NULL,
    status    TEXT    NOT NULL    -- 'Present' or 'Absent'
);
```

---

## 🏛️ Architecture

Smart Angana follows a clean, layered architecture — separating UI, business logic, and data access concerns:

```
┌──────────────────────────────────────────────────┐
│                   app.py (UI Layer)               │
│  Streamlit views: Home, Register, Growth,        │
│  Attendance, Dashboard                            │
└───────────────────────┬──────────────────────────┘
                        │ calls
┌───────────────────────▼──────────────────────────┐
│              services.py (Business Logic)         │
│  register_child(), add_growth_record(),          │
│  mark_attendance(), get_*() queries              │
└────────────┬──────────────────┬──────────────────┘
             │ uses             │ uses
┌────────────▼───────┐  ┌──────▼──────────────────┐
│  utils.py          │  │  db.py (Data Access)     │
│  - calculate_bmi() │  │  - get_connection()      │
│  - get_bmi_cat()   │  │  - init_db()             │
│  - validate_phone()│  │  SQLite: smart_angana.db │
└────────────────────┘  └─────────────────────────-┘
```

---

## 🗺️ Roadmap

The following enhancements are planned for future versions:

- [ ] **📉 Visual Analytics** — Interactive growth trend charts (height/weight over time per child)
- [ ] **📤 Export Reports** — Download attendance and growth data as Excel (`.xlsx`) or PDF
- [ ] **🔐 Authentication** — Role-based secure login for Anganwadi teachers and admin staff
- [ ] **📱 Parent Notifications** — Automated SMS/WhatsApp alerts for growth milestone updates
- [ ] **🔍 Search & Filter** — Advanced filtering on Dashboard tables (by date range, child, status)
- [ ] **☁️ Cloud Deployment** — Host on Streamlit Community Cloud or a lightweight VPS

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'Add: your feature description'`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please ensure your code follows the existing module structure (UI in `app.py`, logic in `services.py`, helpers in `utils.py`).

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👩‍💻 Author

**THEJATHINA** — [GitHub Profile](https://github.com/THEJATHINA)

---

<div align="center">

*Built with ❤️ to support India's Anganwadi childcare ecosystem.*

⭐ **If you found this project helpful, please consider giving it a star!** ⭐

</div>
