# FastAPI URL Shortener API

A simple, fast, and robust URL shortener service built with FastAPI and PostgreSQL, containerized with Docker.

## ✨ Features

-   **Create Short URLs:** Generate a unique, short key for any valid URL.
-   **Redirect:** Accessing the short URL redirects to the original target URL.
-   **Click Tracking:** Counts the number of times a short link is used.
-   **API Documentation:** Automatic, interactive API documentation provided by Swagger UI.

## 🛠️ Tech Stack

-   **Backend:** Python 3.10, FastAPI
-   **Database:** PostgreSQL
-   **Containerization:** Docker, Docker Compose
-   **Database UI:** Adminer

## 🚀 Getting Started

### Prerequisites

-   [Docker](https://www.docker.com/get-started) and [Docker Compose](https://docs.docker.com/compose/install/) must be installed on your machine.

### Installation & Running

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/quochuy-24/FastAPI-URL-shorten-API.git
    cd FastAPI-URL-shorten-API
    ```

2.  **Run the application stack:**
    ```bash
    docker compose up --build -d
    ```
    This command will build the FastAPI application image, pull the PostgreSQL and Adminer images, and start all services.

3.  **The application is now running!**
    -   **API Server:** `http://localhost:8000`
    -   **Interactive API Docs (Swagger UI):** `http://localhost:8000/docs`
    -   **Adminer (Database UI):** `http://localhost:8080`
        -   **System:** `PostgreSQL`
        -   **Server:** `db` (This is the service name from `docker-compose.yml`)
        -   **Username:** `user`
        -   **Password:** `password`
        -   **Database:** `url_db`

## 📖 API Usage

You can use the interactive documentation at `/docs` to test the API endpoints.

### 1. Create a Short URL

-   **Endpoint:** `POST /shorten_url`
-   **Request Body:**
    ```json
    {
      "target_url": "https://www.google.com/search?q=fastapi"
    }
    ```
-   **Success Response:**
    ```json
    {
      "target_url": "https://www.google.com/search?q=fastapi",
      "short_key": "aB7zX9",
      "is_active": true,
      "clicks": 0
    }
    ```

### 2. Redirect to Target URL

-   **Endpoint:** `GET /{short_key}`
-   **Example:** Accessing `http://localhost:8000/aB7zX9` in your browser will redirect you to the original Google search URL.