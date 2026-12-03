# 🚀 ORBITX — Space Colony Management System

### A Database-Driven Platform for Managing the Future of Space Colonization

ORBITX is a full-stack Space Colony Management System designed to organize and manage the essential operations of futuristic space colonies.

The platform provides a centralized interface to manage planetary information, colony infrastructure, crew members, space missions, resources, equipment, research projects and supply operations.

Built using Python Flask, MySQL, HTML, CSS and JavaScript, ORBITX demonstrates how database management concepts can be implemented in a practical, interactive application.

---

## 🌌 Project Overview

As humanity moves closer to space exploration and interplanetary settlement, managing colonies, resources and personnel becomes increasingly complex.

ORBITX addresses this challenge through a centralized management platform that organizes colony-related information using a relational database.

The system allows users to manage records, monitor operations and access structured information through an interactive dashboard.

---

## ✨ Key Features

- **Interactive Dashboard:** View important colony statistics and planetary distribution.
- **Planet Management:** Maintain planetary information and habitability records.
- **Colony Management:** Manage settlements, population and colony capacity.
- **Crew Management:** Maintain astronaut profiles, specializations and experience.
- **Mission Control:** Organize and monitor space missions.
- **Resource Management:** Maintain a structured resource catalogue.
- **Inventory Management:** Track resources available across colonies.
- **Supply Deliveries:** Maintain delivery and supplier records.
- **Equipment Management:** Monitor equipment and maintenance schedules.
- **Research Management:** Organize scientific research projects.
- **Crew Assignments:** Manage crew allocation to missions.
- **CRUD Operations:** Create, Read, Update and Delete database records.
- **System Monitoring:** Display backend and database connection status.
- **Theme Support:** Light and dark interface modes.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Styling and responsive interface |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| Flask | REST API and server |
| MySQL | Relational database |
| MySQL Connector | Python–MySQL connectivity |
| Chart.js | Dashboard visualizations |
| Git & GitHub | Version control |

---

## 🗄️ Database Architecture

ORBITX uses a MySQL relational database named:

`space_colony_db`

The database consists of 10 interconnected tables:

| No. | Table Name | Description |
|---|---|---|
| 01 | planets | Stores planetary information |
| 02 | colonies | Stores colony details |
| 03 | crew_members | Stores astronaut information |
| 04 | missions | Stores space mission records |
| 05 | resources | Stores resource information |
| 06 | colony_inventory | Tracks colony inventory |
| 07 | supply_deliveries | Manages supply delivery records |
| 08 | equipment | Tracks colony equipment |
| 09 | research_projects | Stores scientific research records |
| 10 | crew_assignments | Manages crew-to-mission assignments |

The database uses relational structures and foreign-key relationships to organize information across different modules.

---

## ⚙️ Application Architecture

The application follows a three-layer architecture:

```text
             USER
               |
               ▼
       FRONTEND LAYER
       HTML / CSS / JS
               |
               ▼
        BACKEND LAYER
         Python Flask
               |
               ▼
        DATABASE LAYER
             MySQL
               |
               ▼
       STORED RECORDS
```

**Frontend:** Provides the interface through which users interact with the application.

**Backend:** Processes requests, handles application logic and communicates with the database through API endpoints.

**Database:** Stores and manages structured information using MySQL.

---

## 📁 Project Structure

```text
ORBITX/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   └── requirements.txt
│
├── frontend/
│   └── site.html
│
├── .gitignore
└── README.md
```

---

## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd Space_Colony_Resource_and_Crew_Management_System-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the `backend` folder:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=space_colony_db
DB_PORT=3306
```

Replace the password with your own local MySQL password.

### 6. Set Up MySQL

Create the database and configure the ten required tables using your database schema.

### 7. Run the Backend

From the project root directory:

```bash
python backend/app.py
```

### 8. Launch the Frontend

Open `frontend/site.html` using VS Code Live Server.

The application will communicate with the Flask backend running locally.

---

## 🔐 Security

- Database credentials are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- Database queries use parameterized inputs.
- Backend endpoints manage database operations.

---

## 🎯 Project Objectives

- Apply relational database management concepts in a practical application.
- Implement CRUD operations using Python and MySQL.
- Understand frontend–backend communication.
- Design a multi-module management system.
- Demonstrate database connectivity and API integration.
- Develop a scalable foundation for space-colony operations.

---

## 🔮 Future Enhancements

- Online cloud deployment.
- User authentication and role-based access.
- Advanced analytics and reporting.
- Real-time colony monitoring.
- Automated resource alerts.
- Enhanced mission tracking.
- Interactive planetary visualization.

---

## 👩‍💻 Project Information

**Project Name:** ORBITX — Space Colony Management System

**Project Type:** Individual DBMS Project

**Domain:** Database Management | Space Technology | Full-Stack Development

**Developer:** Aashna Mehta



---

### 🌍 Managing Space Today. Building Civilizations for Tomorrow.

*ORBITX — Beyond Earth, Beyond Limits.*
