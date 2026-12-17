"""Interactive Student Campus Guide for AI Lab 8."""

import argparse
import re
from collections import deque
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


START_NODE = "Helpdesk"

CAMPUS_GRAPH: Dict[str, List[str]] = {
    "Helpdesk": ["Library", "Registration", "Cafeteria"],
    "Library": ["Helpdesk", "Clinic"],
    "Registration": ["Helpdesk", "Administration"],
    "Cafeteria": ["Helpdesk", "Administration"],
    "Clinic": ["Library", "Administration"],
    "Administration": ["Registration", "Cafeteria", "Clinic"],
}

SERVICE_DATA: Dict[str, Dict[str, object]] = {
    "Library": {
        "keywords": ("library", "books", "borrow", "study"),
        "response": "The Library provides books, borrowing, and study spaces.",
    },
    "Registration": {
        "keywords": ("registration", "register", "admission", "enrollment", "course"),
        "response": "The Registration Office handles course enrollment and admission paperwork.",
    },
    "Cafeteria": {
        "keywords": ("cafeteria", "canteen", "food", "lunch", "meal"),
        "response": "The Cafeteria provides meals and student dining services.",
    },
    "Clinic": {
        "keywords": ("clinic", "medical", "doctor", "health", "medicine"),
        "response": "The Clinic provides basic medical and health support.",
    },
}


def normalize_query(query: str) -> str:
    """Convert a query to lowercase text with punctuation removed."""
    return re.sub(r"[^a-z0-9\s]", " ", query.lower())


def tokenize(query: str) -> List[str]:
    """Normalize and split a query into whitespace-separated tokens."""
    normalized = normalize_query(query)
    return [token for token in normalized.split() if token]


def identify_service(tokens: Iterable[str]) -> Optional[str]:
    """Return the service with the strongest keyword match, or None."""
    token_set = set(tokens)
    best_service: Optional[str] = None
    best_score = 0

    for service, details in SERVICE_DATA.items():
        keywords = details["keywords"]
        assert isinstance(keywords, tuple)
        score = sum(1 for keyword in keywords if keyword in token_set)
        if score > best_score:
            best_service = service
            best_score = score

    return best_service


def bfs_route(
    graph: Dict[str, Sequence[str]], start: str, goal: str
) -> Tuple[Optional[List[str]], List[str]]:
    """Find a shortest route with BFS and return the route and visited trace."""
    if start not in graph or goal not in graph:
        return None, []

    queue = deque([start])
    visited = {start}
    trace = [start]
    parent: Dict[str, Optional[str]] = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            break

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
                trace.append(neighbor)

    if goal not in parent:
        return None, trace

    route: List[str] = []
    current: Optional[str] = goal
    while current is not None:
        route.append(current)
        current = parent[current]
    route.reverse()
    return route, trace


def answer_query(query: str) -> str:
    """Build the campus guide response for a student query."""
    tokens = tokenize(query)
    service = identify_service(tokens)

    if service is None:
        return (
            "Sorry, I could not recognize a campus service. "
            "Try library, registration, cafeteria, or clinic."
        )

    route, trace = bfs_route(CAMPUS_GRAPH, START_NODE, service)
    details = SERVICE_DATA[service]
    response = str(details["response"])

    if route is None:
        return f"{response} No route from {START_NODE} is available."

    return (
        f"{response}\n"
        f"Route: {' -> '.join(route)}\n"
        f"BFS visited: {' -> '.join(trace)}"
    )


def run_tests_by_example() -> None:
    """Print the required recognized and unknown sample outputs."""
    examples = [
        "I need help with the library",
        "Where is the registration office?",
        "I am hungry and need food",
        "I need to visit the medical clinic",
        "Where can I rent a bicycle?",
    ]
    for query in examples:
        print(f"\nQuery: {query}")
        print(answer_query(query))


def main() -> None:
    parser = argparse.ArgumentParser(description="Student Campus Guide")
    parser.add_argument("query", nargs="*", help="Campus service query")
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Print three recognized queries and one unknown query",
    )
    args = parser.parse_args()

    if args.examples:
        run_tests_by_example()
    elif args.query:
        print(answer_query(" ".join(args.query)))
    else:
        print("Student Campus Guide")
        print("Type a campus service query, or 'quit' to exit.")
        while True:
            try:
                query = input("\nYour query: ").strip()
            except EOFError:
                break
            if not query:
                continue
            if query.lower() in {"quit", "exit"}:
                break
            print(answer_query(query))


if __name__ == "__main__":
    main()
