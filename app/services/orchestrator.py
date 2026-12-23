from sqlalchemy.orm import Session

from app.services.policy_service import search_policy
from app.services.order_service import get_order_details
from app.services.escalation_service import create_escalation
from app.services.ai_service import get_ai_response
from app.services.guardrails import is_risky_question

def handle_customer_question(
    question: str,
    db: Session,
    order_id: int | None = None,
) -> dict:
    print("CUSTOMER QUESTION RECEIVED:", question, flush=True)

    question_lower = question.lower()

    risky_words = [
        "fraud",
        "legal",
        "complaint",
        "dispute",
        "chargeback",
        "damaged",
        "threat",
    ]

    if is_risky_question(question):
        create_escalation(question, order_id, db)

        return {
        "answer": "Your request has been forwarded to human support. Our support team will assist you.",
        "escalated": True
       }

    context = ""

    # Get real order information
    if order_id is not None:
        order = get_order_details(order_id, db)

        if not order:
            return {
                "answer": "Order not found. Please check your order ID.",
                "escalated": False
            }

        context += f"""
        Order Details:
        Order ID: {order['order_id']}
        Customer: {order['customer_name']}
        Product: {order['product_name']}
        Status: {order['status']}
        Amount: {order['amount']}
        """

    # Get store policy information
    policy = search_policy(question)

    if policy != "No matching policy information found.":
        context += f"\nStore Policy:\n{policy}"

    if not context:
        create_escalation(question, order_id, db)

        return {
            "answer": "I couldn't find enough information. Your question has been forwarded to human support.",
            "escalated": True
        }

    # Generate AI answer
    try:
        answer = get_ai_response(question, context)

        if not answer:
            raise ValueError("AI response unavailable")

        return {
            "answer": answer,
            "escalated": False
        }

    except Exception as e:
        print("GEMINI ERROR:", repr(e),flush=True)

        create_escalation(question, order_id, db)

        return {
            "answer": "AI service error. Check terminal.",
            "escalated": True
        }