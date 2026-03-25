# Dockerized Data Pipeline

## 📌 Overview

This project is a data pipeline built with Python that extracts data from a public API, transforms it, and stores it in PostgreSQL. The application is fully containerized using Docker and orchestrated with Docker Compose.

## 🧱 Tech Stack

- Python
- Pandas
- PostgreSQL
- Docker
- Docker Compose

## ⚙️ Architecture

- `pipeline`: Python ETL script
- `db`: PostgreSQL database

## 🚀 How to Run

```bash
docker compose up --build
```

## 📊 Features

- API data extraction
- Data transformation with pandas
- Persistent storage in PostgreSQL
- Multi-container architecture

## 📸 Example Output

Data is stored in a PostgreSQL table called posts.

## ☁️ Future Improvements

- AWS deployment
- Scheduled execution (cron)
- Data visualization dashboard
