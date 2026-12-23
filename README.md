# AI Customer Support Agent

An AI-powered customer support system built using FastAPI, Python, SQLite, and Google Gemini. It answers customer questions using store policies and real-time order information while escalating sensitive or risky requests to human support.

## Features

- **AI-powered responses:** Uses Google Gemini to generate customer support answers.
- **Order management:** Retrieves customer order details from SQLite.
- **Policy-based answers:** Reads information from the store policy document.
- **Human escalation:** Automatically forwards risky or sensitive questions to human support.
- **Escalation tracking:** Stores escalated requests in the database.
- **REST API:** Provides endpoints through FastAPI.
- **Automated testing:** Includes pytest tests for important API features.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

## Project Structure

```text
customer-support-agent/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── knowledge/
│   │   └── policies/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd customer-support-agent
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate it on Windows:

```powershell
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

6. Start the application:

```bash
uvicorn app.main:app --reload
```

7. Open the API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/orders/` | Create an order |
| GET | `/orders/` | Retrieve all orders |
| GET | `/orders/{order_id}` | Retrieve an order |
| POST | `/support/chat` | Ask a customer support question |
| GET | `/escalations/` | View escalated requests |

## Run Tests

```bash
python -m pytest -v
```

## AI Usage

Google Gemini is used to generate responses based on the available order details and store policy context. The application also uses rule-based checks to identify risky requests and escalate them to human support.

## Future Improvements

- Add customer authentication.
- Improve policy search using semantic retrieval.
- Add an admin dashboard for escalations.
- Add more comprehensive automated tests.
- Improve logging and error monitoring.

## Author

Developed as an AI engineering project for India AI Open 2026.