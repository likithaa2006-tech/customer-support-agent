# AI-Powered Customer Support Agent

An AI-powered customer support application built using FastAPI, Python, SQLite, and Google's Gemini API. It answers customer questions using store policies and order information and escalates risky requests to human support.

## Features

- AI-powered customer question answering.
- Store policy-based responses.
- Order information retrieval.
- Risk detection and human-support escalation.
- Chatbot web interface.
- REST API endpoints.
- Automated tests using Pytest.

## Technology Stack

- Backend: Python, FastAPI
- AI: Google Gemini API
- Database: SQLite, SQLAlchemy
- Frontend: HTML, CSS, JavaScript
- Testing: Pytest

## Project Structure

```text
customer-support-agent/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── knowledge/
│   ├── schemas/
│   ├── services/
│   ├── static/
│   └── main.py
├── tests/
├── .env.example
├── .gitignore
├── ARCHITECTURE.md
├── README.md
└── requirements.txt
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/likithaa2006-tech/customer-support-agent.git
cd customer-support-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual API key.

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload --port 8001
```

Open the chatbot:

http://127.0.0.1:8001/

Open API documentation:

http://127.0.0.1:8001/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Chatbot interface |
| GET | /health | Health check |
| POST | /support/chat | Customer chat |
| GET | /orders/ | List orders |
| POST | /orders/ | Create an order |
| GET | /orders/{order_id} | Get order details |
| GET | /escalations/ | View escalations |

## Testing

Run automated tests:

```bash
python -m pytest -v
```

## Test Login / Demo Data

This application currently uses order IDs rather than a customer login system.

Example demo order:

- Order ID: 1
- Customer: Anu
- Product: Laptop
- Status: Shipped
- Amount: ₹45,000

No customer login is currently required.

## Feature Status

| Feature | Status |
|---|---|
| FastAPI backend | Implemented |
| Gemini AI integration | Implemented |
| Order management | Implemented |
| Store policy lookup | Implemented |
| Risk detection | Implemented |
| Human escalation | Implemented |
| Chatbot interface | Implemented |
| Automated tests | Implemented |
| Public deployment | Pending |

## AI Usage Log

- Google Gemini API is used to generate customer support responses.
- AI receives the customer question and relevant order and policy context.
- AI tools were used during development to assist with implementation, debugging, and documentation.
- Generated code and responses were reviewed and tested during development.

## Future Improvements

- Customer authentication.
- Semantic policy search.
- Human-support dashboard.
- Improved logging and monitoring.
- Multilingual customer support.

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for the system architecture, components, data model, request flow, and design trade-offs.