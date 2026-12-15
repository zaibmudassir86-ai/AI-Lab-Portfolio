"""Lab 8: Mid-Term Integrated Student Campus Guide."""
from collections import deque
import re
import sys

# PEAS: Performance = correct service, shortest route, safe fallback.
# Environment = fixed campus map and student text queries.
# Actuators = terminal messages. Sensors = query typed by the student.
# Assumptions: partially observable, deterministic, discrete, and static.

START_LOCATION = "Helpdesk"
CAMPUS_GRAPH = {
    "Helpdesk": ["Administration Office", "Library"],
    "Administration Office": ["Helpdesk", "Registration Office", "Accounts Office"],
    "Library": ["Helpdesk", "IT Department"],
    "Registration Office": ["Administration Office", "Accounts Office"],
    "Accounts Office": ["Administration Office", "Registration Office", "IT Department"],
    "IT Department": ["Library", "Accounts Office"],
}
SERVICE_RULES = {
    "Library": {
        "keywords": {"library", "book", "books", "borrow", "return", "reading", "journal"},
        "response": "For books, borrowing, returns, or library facilities, visit the Library desk. Ask staff about current opening hours.",
    },
    "Registration Office": {
        "keywords": {"registration", "register", "enrollment", "enrolment", "enroll", "enrol", "course", "semester"},
        "response": "For student registration or enrollment questions, contact the Registration Office. Confirm deadlines and required documents with staff.",
    },
    "Accounts Office": {
        "keywords": {"fee", "fees", "payment", "pay", "voucher", "dues", "bill", "scholarship"},
        "response": "For fee, payment, voucher, or dues questions, contact the Accounts Office. Verify amounts and deadlines with authorized staff.",
    },
    "IT Department": {
        "keywords": {"wifi", "internet", "password", "login", "portal", "lms", "email", "computer", "technical"},
        "response": "For Wi-Fi, LMS, portal, login, or technical problems, contact the IT Department. Never share your password.",
    },
}
STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "i", "me", "my", "to", "for",
    "of", "with", "where", "can", "get", "do", "how", "please", "help",
    "you", "tell", "about", "need", "want", "at", "in", "on", "and", "what",
}


def clean_and_tokenize(query):
    """Lowercase text, remove punctuation, and filter common words."""
    words = re.findall(r"[a-z0-9]+", query.lower())
    return [word for word in words if word not in STOP_WORDS]


def classify_query(tokens):
    """Select the highest keyword score; ties and no matches return None."""
    token_set = set(tokens)
    scores = {
        service: len(token_set.intersection(details["keywords"]))
        for service, details in SERVICE_RULES.items()
    }
    highest = max(scores.values(), default=0)
    if highest == 0:
        return None
    winners = [service for service, score in scores.items() if score == highest]
    return winners[0] if len(winners) == 1 else None


def bfs_route(graph, start, goal):
    """Return a shortest path and visited-node trace using BFS."""
    if start not in graph or goal not in graph:
        return None, []
    queue = deque([[start]])
    visited = {start}
    trace = []
    while queue:
        path = queue.popleft()
        current = path[-1]
        trace.append({"visited": current, "queue_size": len(queue)})
        if current == goal:
            return path, trace
        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])
    return None, trace


def answer_query(query):
    """Clean, classify, search, and prepare a response."""
    tokens = clean_and_tokenize(query)
    service = classify_query(tokens)
    if service is None:
        return {
            "query": query, "tokens": tokens, "service": None,
            "route": None, "trace": [],
            "response": "Sorry, I could not identify the correct service. Please visit the Helpdesk and ask a university staff member.",
        }
    route, trace = bfs_route(CAMPUS_GRAPH, START_LOCATION, service)
    return {
        "query": query, "tokens": tokens, "service": service,
        "route": route, "trace": trace,
        "response": SERVICE_RULES[service]["response"],
    }


def print_result(result):
    print("\nStudent query:", result["query"])
    print("Clean tokens:", result["tokens"])
    if result["service"] is None:
        print("Detected service: Unknown")
        print("BFS route: Not searched")
    else:
        print("Detected service:", result["service"])
        print("BFS route:", " -> ".join(result["route"]))
        print("Path length:", len(result["route"]) - 1, "edge(s)")
        print("BFS trace:")
        for step in result["trace"]:
            print("  Visited:", step["visited"], "| Queue size:", step["queue_size"])
    print("Assistant:", result["response"])
    print("Note: This is a classroom demonstration, not official university advice.")
    print("=" * 76)


def run_demo():
    """Run three recognized queries and one unknown query."""
    examples = [
        "I need help finding a book in the library",
        "Where is the registration office for semester enrollment?",
        "How can I pay my semester fee voucher?",
        "Can you tell me the campus swimming pool timings?",
    ]
    for query in examples:
        print_result(answer_query(query))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
        return
    print("Student Campus Guide")
    print("Ask about the library, registration, fees, or IT support.")
    print("Type 'quit' to exit.")
    while True:
        try:
            query = input("\nYour query: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye. For confirmed information, contact university staff.")
            break
        if query.lower() in {"quit", "exit"}:
            print("Goodbye. For confirmed information, contact university staff.")
            break
        if not query:
            print("Please enter a question.")
            continue
        print_result(answer_query(query))


if __name__ == "__main__":
    main()
