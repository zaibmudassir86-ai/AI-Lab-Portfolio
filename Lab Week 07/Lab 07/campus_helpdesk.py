"""Lab 7: Integrated Campus Helpdesk Assistant.

Cleans a student query, classifies it with keyword rules, then uses BFS
to find a route from the Helpdesk to the relevant campus service.
This is a classroom prototype, not official university advice.
"""
from collections import deque
import re
import sys

# PEAS specification
# Performance: relevant topic, valid shortest route, clear and safe response.
# Environment: fixed campus support map and student text queries.
# Actuators: print the topic, route, search trace, and guidance message.
# Sensors: read the student's text query from the terminal.
# Assumptions: partially observable and deterministic. The agent cannot see
# the student's full situation, but fixed rules and graph give repeatable output.

START_LOCATION = "Helpdesk"

# Undirected graph: each connection can be travelled in both directions.
CAMPUS_GRAPH = {
    "Helpdesk": ["Administration Office", "Admission Office"],
    "Administration Office": ["Helpdesk", "Examination Office", "Accounts Office"],
    "Admission Office": ["Helpdesk", "Accounts Office"],
    "Examination Office": ["Administration Office", "IT Department"],
    "Accounts Office": ["Administration Office", "Admission Office", "IT Department"],
    "IT Department": ["Examination Office", "Accounts Office"],
}

# Transparent keyword rules. This is not a trained machine learning model.
TOPIC_RULES = {
    "Admission Office": {
        "keywords": {"admission", "registration", "register", "enrollment", "enroll", "apply"},
        "response": "For admission or registration guidance, contact the Admission Office. Confirm current requirements with university staff.",
    },
    "Accounts Office": {
        "keywords": {"fee", "fees", "payment", "pay", "scholarship", "dues", "invoice", "voucher"},
        "response": "For fee, payment, or voucher questions, contact the Accounts Office. Verify amounts and deadlines with official staff.",
    },
    "Examination Office": {
        "keywords": {"exam", "examination", "result", "results", "transcript", "marks", "grade", "paper"},
        "response": "For examination, result, or transcript questions, contact the Examination Office. Check official notices for confirmed dates.",
    },
    "IT Department": {
        "keywords": {"wifi", "internet", "password", "login", "portal", "lms", "email", "computer", "technical"},
        "response": "For portal, login, internet, or technical issues, contact the IT Department. Do not share your password.",
    },
    "Administration Office": {
        "keywords": {"administration", "admin", "document", "documents", "certificate", "identity", "card", "id", "record", "records", "office"},
        "response": "For general student records or administrative documents, contact the Administration Office. Ask staff which documents are required.",
    },
}


def clean_and_tokenize(text):
    """Lowercase text, remove punctuation, and return useful word tokens."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    stop_words = {
        "a", "an", "the", "is", "are", "am", "i", "me", "my", "to",
        "for", "of", "with", "where", "can", "get", "do", "how",
        "please", "help", "you", "tell", "about", "university",
    }
    return [word for word in words if word not in stop_words]


def classify_query(tokens):
    """Return a service using explicit keyword rules."""
    token_set = set(tokens)
    for service, details in TOPIC_RULES.items():
        if token_set.intersection(details["keywords"]):
            return service
    return None


def bfs_route(graph, start, goal):
    """Return the shortest unweighted route and a queue trace using BFS."""
    if start not in graph or goal not in graph:
        return None, []

    queue = deque([[start]])
    visited = {start}
    trace = []

    while queue:
        path = queue.popleft()
        current = path[-1]
        trace.append({"current": current, "queue_size": len(queue)})

        if current == goal:
            return path, trace

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None, trace


def answer_query(query):
    """Clean, classify, search, and prepare a response for one query."""
    tokens = clean_and_tokenize(query)
    service = classify_query(tokens)

    if service is None:
        return {
            "query": query,
            "tokens": tokens,
            "service": None,
            "route": None,
            "trace": [],
            "response": (
                "Sorry, I could not identify the right support service. "
                "Please visit the Helpdesk and ask a university staff member. "
                "This assistant provides basic guidance only."
            ),
        }

    route, trace = bfs_route(CAMPUS_GRAPH, START_LOCATION, service)
    return {
        "query": query,
        "tokens": tokens,
        "service": service,
        "route": route,
        "trace": trace,
        "response": TOPIC_RULES[service]["response"],
    }


def print_result(result):
    print("\nStudent query:", result["query"])
    print("Clean tokens:", result["tokens"])

    if result["service"] is None:
        print("Detected topic: Unknown")
        print("Route: Not searched")
    else:
        print("Detected service:", result["service"])
        print("BFS route:", " -> ".join(result["route"]))
        print("Path length:", len(result["route"]) - 1, "edge(s)")
        print("BFS trace:")
        for step in result["trace"]:
            print("  Visited:", step["current"], "| Queue size:", step["queue_size"])

    print("Assistant:", result["response"])
    print("Note: This is a simple educational assistant, not official university advice.")
    print("=" * 72)


def run_demo():
    """Run three known topics and one unknown query for verification."""
    demo_queries = [
        "Where can I get help with registration?",
        "How do I pay my semester fee voucher?",
        "Where can I ask about my exam result?",
        "Can you tell me about the university swimming pool?",
    ]
    for query in demo_queries:
        print_result(answer_query(query))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
        return

    print("Campus Helpdesk Assistant")
    print("Type your question, or type 'quit' to exit.")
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
