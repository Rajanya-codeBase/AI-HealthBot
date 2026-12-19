# 🩺 AI HealthBot – AI-Powered Personalized Healthcare Assistant

<p align="center">

  **Your Personal AI-Powered Health, Nutrition & Fitness Companion**

  [![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ai-healthbot-rs-04.streamlit.app/)
  [![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](https://www.java.com/)
  [![Spring Boot](https://img.shields.io/badge/Spring%20Boot-Backend-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)](https://spring.io/projects/spring-boot)
  [![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)

</p>

---

## 🌐 Live Application

**Try AI HealthBot here:**

### 👉 https://ai-healthbot-rs-04.streamlit.app/

AI HealthBot is a personalized AI-powered healthcare assistant designed to help users understand their nutritional needs, analyze food, monitor fitness activities, and track their health progress.

---

## 📌 Project Overview

AI HealthBot is an intelligent healthcare and wellness platform that combines Artificial Intelligence, Machine Learning-powered capabilities, and modern web technologies to provide personalized health assistance.

The application uses Google's Gemini AI to generate intelligent responses and provide personalized recommendations based on user inputs.

It features a Streamlit-based interactive frontend, a Spring Boot REST API backend, and a MySQL database for secure user authentication and health progress management.

The primary goal is to make health, nutrition, and fitness guidance more accessible through an intelligent and user-friendly platform.

## ✨ Key Features

### 🤖 AI-Powered Health Assistant
- Intelligent health-related assistance using Google Gemini AI.
- Personalized responses based on user queries.
- Interactive AI-powered health guidance.

### 🥗 Nutrition & Diet Assistance
- Personalized nutrition recommendations.
- Dietary preference support.
- Health goal-based food suggestions.
- Assistance with maintaining healthy eating habits.

### 🍎 Food Analysis
- AI-powered food image analysis.
- Upload food images for intelligent analysis.
- Get nutritional insights and food-related recommendations.

### 💪 Fitness & Workout Assistance
- Personalized fitness guidance.
- Workout recommendations.
- Activity-based health suggestions.
- Support for different fitness goals.

### 📊 Health Progress Tracking
- Record daily water intake.
- Track physical activity.
- Monitor sleep duration.
- Record daily mood.
- Save and retrieve progress records.
- View historical health progress.

### 🔐 User Authentication
- User registration.
- Secure login and logout.
- Password-based authentication.
- Backend-managed user sessions.
- User-specific progress management.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | Python, Streamlit |
| Backend | Java, Spring Boot |
| AI Integration | Google Gemini API |
| Database | MySQL / TiDB Cloud |
| ORM | Spring Data JPA, Hibernate |
| Security | Spring Security |
| Session Management | Spring Session JDBC |
| API Communication | REST API, HTTP Requests |
| Backend Build Tool | Maven |
| Containerization | Docker |
| Frontend Deployment | Streamlit Community Cloud |
| Backend Deployment | Render |
| Version Control | Git & GitHub |

---

## 🏗️ System Architecture

AI HealthBot follows a frontend-backend architecture.

```text
             USER
               |
               |
       STREAMLIT FRONTEND
          (Python)
               |
       -----------------
       |               |
   Gemini API      REST API
                       |
                       |
              SPRING BOOT BACKEND
                    (Java)
                       |
             -------------------
             |                 |
       Spring Security    Spring Data JPA
             |                 |
             |                 |
             -------------------
                       |
                       |
                 MYSQL DATABASE
                  (TiDB Cloud)
```

### Application Workflow

1. Users access the AI HealthBot web application.
2. Users register or log in through the authentication system.
3. The Streamlit frontend communicates with the Spring Boot backend through REST APIs.
4. The backend validates authentication requests and manages user sessions.
5. User information and health progress records are stored in the MySQL database.
6. Google Gemini AI processes AI-related requests and generates responses.
7. The frontend displays personalized results and health insights.

---

## 📂 Project Structure

```text
AI-HealthBot/
│
├── Backend/
│   └── aihealthbot/
│       ├── src/
│       │   ├── main/
│       │   │   ├── java/
│       │   │   │   └── org/example/aihealthbot/
│       │   │   │       ├── config/
│       │   │   │       │   └── SecurityConfig.java
│       │   │   │       │
│       │   │   │       ├── controller/
│       │   │   │       │   ├── AuthController.java
│       │   │   │       │   └── ProgressController.java
│       │   │   │       │
│       │   │   │       ├── dto/
│       │   │   │       │   ├── AuthResponse.java
│       │   │   │       │   ├── LoginRequest.java
│       │   │   │       │   └── RegisterRequest.java
│       │   │   │       │
│       │   │   │       ├── entity/
│       │   │   │       │   ├── User.java
│       │   │   │       │   └── ProgressRecord.java
│       │   │   │       │
│       │   │   │       ├── exception/
│       │   │   │       │   └── GlobalExceptionHandler.java
│       │   │   │       │
│       │   │   │       ├── repository/
│       │   │   │       │   ├── UserRepository.java
│       │   │   │       │   └── ProgressRepository.java
│       │   │   │       │
│       │   │   │       └── service/
│       │   │   │           ├── AuthService.java
│       │   │   │           └── CustomUserDetailsService.java
│       │   │   │
│       │   │   └── resources/
│       │   │       └── application.properties
│       │   │
│       │   └── test/
│       │
│       ├── Dockerfile
│       ├── pom.xml
│       ├── mvnw
│       └── mvnw.cmd
│
├── Frontend/
│   ├── nutrition1.py
│   ├── TabFeatures.py
│   └── requirements.txt
│
├── .streamlit/
│   └── config.toml
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

Follow these steps to run AI HealthBot locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Rajanya-codeBase/AI-HealthBot.git
```

Navigate to the project directory:

```bash
cd AI-HealthBot
```

### 2. Backend Setup (Spring Boot)

Navigate to the backend directory:

```bash
cd Backend/aihealthbot
```

Build the Spring Boot application:

**Windows:**

```bash
mvnw.cmd clean install
```

**Linux / macOS:**

```bash
./mvnw clean install
```

Configure your database credentials in `application.properties` or through environment variables.

Start the backend:

**Windows:**

```bash
mvnw.cmd spring-boot:run
```

**Linux / macOS:**

```bash
./mvnw spring-boot:run
```

The backend will run at:

```text
http://localhost:8080
```

### 3. Frontend Setup (Streamlit)

Open a new terminal and navigate to the project root.

Install the required Python dependencies:

```bash
pip install -r Frontend/requirements.txt
```

Configure your environment variables.

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
SPRING_BOOT_API_URL=http://localhost:8080
```

Run the Streamlit application:

```bash
streamlit run Frontend/nutrition1.py
```

The frontend will be available at:

```text
http://localhost:8501
```

---

## 🔑 Environment Variables

The application requires environment variables for API integration and database connectivity.

### Frontend Configuration

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Google Gemini API key |
| `SPRING_BOOT_API_URL` | Spring Boot backend base URL |

Example:

```env
GOOGLE_API_KEY=your_api_key
SPRING_BOOT_API_URL=https://your-backend.onrender.com
```

### Backend Configuration

| Variable | Description |
|---|---|
| `DB_USERNAME` | Database username |
| `DB_PASSWORD` | Database password |
| `SPRING_DATASOURCE_URL` | Database JDBC connection URL |

Never expose API keys, database passwords, or other sensitive credentials in your GitHub repository.

---

## ☁️ Deployment

AI HealthBot is deployed using cloud-based hosting services.

### Frontend – Streamlit Community Cloud

The Streamlit frontend is deployed on Streamlit Community Cloud.

**Live URL:**

https://ai-healthbot-rs-04.streamlit.app/

Required Streamlit secrets:

```toml
GOOGLE_API_KEY = "your_google_api_key"
SPRING_BOOT_API_URL = "https://your-backend.onrender.com"
```

### Backend – Render

The Spring Boot backend is deployed on Render as a Docker-based Web Service.

Deployment configuration:

- Runtime: Docker
- Branch: `main`
- Root Directory: `Backend/aihealthbot`
- Dockerfile: `Dockerfile`
- Database: TiDB Cloud / MySQL-compatible database

Configure the database credentials and other required environment variables in the Render Environment settings.

### Database – TiDB Cloud

The application uses a MySQL-compatible cloud database to store:

- User account information.
- User authentication data.
- Health progress records.
- Spring Session JDBC data.

---

## 🔌 REST API Endpoints

The Spring Boot backend exposes REST APIs for authentication and health progress management.

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Authenticate a user |
| POST | `/api/auth/logout` | Log out the current user |

### Progress APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/progress/save` | Save health progress |
| GET | `/api/progress/my-records` | Retrieve user progress records |

**Base URL (local):**

```text
http://localhost:8080
```

**Base URL (production):**

```text
https://your-backend.onrender.com
```

---

## 🔒 Security

AI HealthBot incorporates security-related practices such as:

- Spring Security-based authentication.
- Server-managed HTTP sessions.
- HTTP-only session cookies.
- Environment-based secret management.
- User-specific health progress access.
- Separation of frontend and backend responsibilities.

Sensitive credentials should always be configured through environment variables or secure hosting secrets.

---

## 🚀 Future Enhancements

Some potential improvements include:

- Advanced AI-powered health recommendations.
- Personalized diet planning.
- Advanced nutrition analytics.
- Interactive health dashboards.
- More detailed fitness tracking.
- Health report generation.
- Enhanced progress visualization.
- Additional AI-powered healthcare features.

---

## 🎯 Project Objective

The objective of AI HealthBot is to develop an intelligent and accessible healthcare assistant that combines generative AI with modern web technologies.

By integrating AI-powered assistance, nutrition guidance, fitness support, and health progress tracking, the platform aims to encourage healthier lifestyles and better personal wellness management.

**Disclaimer:** AI HealthBot is intended for general health and wellness assistance. It is not a substitute for professional medical advice, diagnosis, or treatment.

---

## 👩‍💻 Developer

**Developed by: Rajanya Saha**

GitHub: [Rajanya-codeBase](https://github.com/Rajanya-codeBase)

Project Repository: [AI-HealthBot](https://github.com/Rajanya-codeBase/AI-HealthBot)

Live Application: [AI HealthBot – Try Now](https://ai-healthbot-rs-04.streamlit.app/)

---

<p align="center">

  **Built with ❤️ using Python, Java, Spring Boot, Streamlit, MySQL & Google Gemini AI.**

</p>
