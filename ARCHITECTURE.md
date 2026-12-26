# Customer Support Agent – Architecture

## 1. Project Overview

The Customer Support Agent is an AI-powered application that helps customers get answers to questions about orders and store policies. It uses Google's Gemini API to generate responses and includes guardrails to identify risky requests and forward them to human support.

## 2. System Architecture

```text
             Customer
                |
                v
        Chat User Interface
          (HTML, CSS, JS)
                |
                v
           FastAPI Backend
                |
                v
          Support API Route
                |
                v
        Request Orchestrator
          /      |       \
         /       |        \
        v        v         v
   Guardrails  Order     Policy
               Service   Service
                  |         |
                  v         v
              SQLite    Store Policy
              Database    File
                  |
                  v
             Gemini AI
                  |
                  v
          Generated Response
                  |
                  v
             Customer

Risky requests → Escalation Service → SQLite Database
```

## 3. Main Components

### Frontend
- HTML provides the chatbot structure.
- CSS provides the user interface styling.
- JavaScript sends customer questions to the FastAPI backend and displays responses.

### Backend
- FastAPI handles HTTP requests.
- Support routes process customer questions.
- Order routes provide order information.
- Escalation routes retrieve human-support escalations.

### AI Service
- Integrates with Google's Gemini API.
- Generates responses using customer questions and available context.
- Uses supplied order and policy information to guide responses.

### Guardrails
- Checks customer messages for risky keywords.
- Identifies requests requiring human assistance.
- Prevents risky requests from following the normal AI response flow.

### Database
- SQLite stores order and escalation information.
- SQLAlchemy manages database models and operations.

### Knowledge Base
- Store policies are maintained in a text file.
- The policy service searches the available policy information.

## 4. Data Model

### Order
- id: Unique order identifier.
- customer_name: Customer name.
- product_name: Product name.
- status: Current order status.
- amount: Order amount.

### Escalation
- Stores customer requests requiring human support.
- Maintains escalation information in the database.

## 5. Request Processing Flow

1. Customer enters a question in the chatbot.
2. Frontend sends the question and optional order ID to the backend.
3. FastAPI forwards the request to the orchestrator.
4. Guardrails check whether the request is risky.
5. If risky, the escalation service creates an escalation record.
6. Otherwise, order and policy information are retrieved when applicable.
7. Gemini generates a response using the available context.
8. The response is returned to the frontend.

## 6. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Displays chatbot interface |
| GET | /health | Checks application health |
| POST | /support/chat | Processes customer questions |
| GET | /orders/ | Retrieves orders |
| POST | /orders/ | Creates an order |
| GET | /orders/{order_id} | Retrieves a specific order |
| GET | /escalations/ | Retrieves escalations |

## 7. Technology Stack

- Python
- FastAPI
- Google Gemini API
- SQLite
- SQLAlchemy
- HTML
- CSS
- JavaScript
- Pytest

## 8. Design Trade-offs

- SQLite was selected for simple database setup and lightweight storage.
- FastAPI was selected for building REST APIs.
- A separate AI service keeps Gemini integration separate from request processing.
- Guardrails are checked before generating normal AI responses.
- Store policies are maintained in a text file for easy updates.

## 9. Future Improvements

- Add customer authentication.
- Improve policy retrieval using semantic search.
- Add an admin dashboard for escalations.
- Improve logging and monitoring.
- Add more comprehensive automated tests.
- Support additional languages.