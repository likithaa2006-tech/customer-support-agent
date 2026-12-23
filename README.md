# AI Customer Support Agent

An AI-powered customer support application built using **Python, FastAPI, SQLite and Google Gemini**. It answers customer questions using store policies and live order information, and escalates sensitive issues to human support.

## Features

- **AI Chatbot:** Answers customer questions using Google Gemini.
- **Order Tracking:** Retrieves customer order details from SQLite.
- **Policy-Based Answers:** Uses the store's return, refund and cancellation policies.
- **Human Escalation:** Escalates risky or sensitive customer requests.
- **Guardrails:** Prevents the AI from independently handling sensitive cases.
- **Web Interface:** Simple chat interface built with HTML, CSS and JavaScript.
- **REST API:** FastAPI endpoints for orders, customer support and escalations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API |
| SQLite | Database |
| SQLAlchemy | Database operations |
| Google Gemini | AI-generated responses |
| HTML, CSS, JavaScript | Chat interface |
| Pytest | Automated testing |

## Project Structure

```text
customer-support-agent/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── db/
│   │   ├── models/
│   │   └── repositories/
│   ├── knowledge/
│   │   └── policies/
│   ├── schemas/
│   ├── services/
│   ├── static/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   └── main.py
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/likithaa2006-tech/customer-support-agent.git
cd customer-support-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual API key to GitHub.

## Run the Application

```bash
python -m uvicorn app.main:app --reload --port 8001
```

Open the application:

http://127.0.0.1:8001/

API documentation:

http://127.0.0.1:8001/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Chat interface |
| GET | `/health` | Health check |
| POST | `/orders/` | Create an order |
| GET | `/orders/` | Retrieve all orders |
| GET | `/orders/{order_id}` | Retrieve an order |
| POST | `/support/chat` | Ask the AI assistant |
| GET | `/escalations/` | View escalated requests |

## Run Tests

```bash
python -m pytest -v
```

## AI Usage

Google Gemini is used to generate customer support responses.

The application provides relevant order details and store policy information as context. The AI is instructed to answer only from the supplied context.

A separate guardrail mechanism identifies sensitive requests and forwards them to human support.

## Future Improvements

- Admin dashboard for managing escalations.
- More advanced policy retrieval.
- Customer authentication.
- Improved conversation history.
- Human support response management.

## Author

Developed as an AI customer support project for India AI Open 2026.