from pathlib import Path

POLICY_FILE = (
    Path(__file__).resolve().parents[1]
    / "knowledge"
    / "policies"
    / "store_policy.txt"
)


def get_store_policy():
    if not POLICY_FILE.exists():
        return ""

    return POLICY_FILE.read_text(encoding="utf-8")


def search_policy(question: str):
    policy = get_store_policy()

    if not policy:
        return "Store policy information is unavailable."

    keywords = question.lower().split()

    matching_lines = [
        line for line in policy.splitlines()
        if any(word in line.lower() for word in keywords)
    ]

    if not matching_lines:
        return "No matching policy information found."

    return "\n".join(matching_lines)