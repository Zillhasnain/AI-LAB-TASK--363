# Lab 8 - Student Campus Guide Report

## 1. Problem and Agent Design

The agent receives one short student query and chooses a relevant campus service. It also
prints a route from the Helpdesk. The services are Library, Registration, Cafeteria, and
Clinic.

## 2. PEAS Specification

| Component | Description |
|---|---|
| Performance measure | Correct service identification, valid shortest route, and sensible fallback |
| Environment | Small, static, fully observable campus graph |
| Actuators | Text response, route display, and interactive input |
| Sensors | Student text entered through the command line |

The agent is a goal-based, rule-based program operating in a static and deterministic
environment. It is also partially rule-based and partially search-based.

## 3. Graph

```text
                 Library
                /       \
Helpdesk -------            Clinic
   |      \             /
   |       \ Cafeteria /
   |             \   /
Registration ---- Administration
```

The graph has six nodes: Helpdesk, Library, Registration, Cafeteria, Clinic, and
Administration. It is implemented as an undirected adjacency dictionary in
`campus_guide.py`.

## 4. Keyword-to-Service Mapping

| Service | Example keywords | Short response |
|---|---|---|
| Library | library, books, borrow, study | Books, borrowing, and study spaces |
| Registration | registration, register, admission, enrollment, course | Enrollment and admission paperwork |
| Cafeteria | cafeteria, canteen, food, lunch, meal | Meals and dining services |
| Clinic | clinic, medical, doctor, health, medicine | Basic medical and health support |

## 5. Algorithm

The input is converted to lowercase and punctuation is removed. It is then split into
tokens. The program counts matching keywords for each service and selects the service with
the highest score. If no keyword matches, it returns a fallback message.

BFS starts at the Helpdesk and expands neighbors in first-in, first-out order. It finds a
shortest route to the destination and also records the visited trace.

## 6. Recognized and Unknown Test Evidence

```text
Query: I need help with the library
The Library provides books, borrowing, and study spaces.
Route: Helpdesk -> Library
BFS visited: Helpdesk -> Library -> Registration -> Cafeteria

Query: Where is the registration office?
The Registration Office handles course enrollment and admission paperwork.
Route: Helpdesk -> Registration
BFS visited: Helpdesk -> Library -> Registration -> Cafeteria -> Clinic

Query: I am hungry and need food
The Cafeteria provides meals and student dining services.
Route: Helpdesk -> Cafeteria
BFS visited: Helpdesk -> Library -> Registration -> Cafeteria -> Clinic -> Administration

Query: I need to visit the medical clinic
The Clinic provides basic medical and health support.
Route: Helpdesk -> Library -> Clinic
BFS visited: Helpdesk -> Library -> Registration -> Cafeteria -> Clinic -> Administration

Query: Where can I rent a bicycle?
Sorry, I could not recognize a campus service. Try library, registration, cafeteria, or clinic.
```

The registration office route is directly adjacent to Helpdesk, so the shortest route is
`Helpdesk -> Registration`. The BFS visited trace may differ in detail, but every route
and adjacency in the program is valid.

## 7. Labs 1-7 Revision Checklist

- [x] AI paradigms: rule-based and search-based agent
- [x] Intelligent agents and PEAS
- [x] Environment classification
- [x] Graph representation
- [x] Breadth-first search
- [x] Basic text preprocessing and tokenization
- [x] Dictionary-based knowledge representation
- [x] Rule-based decision making
- [x] Testing with recognized and unrecognized inputs

## 8. Viva Explanation

The agent normalizes the student's words and applies keyword rules to identify a service.
BFS represents the campus as a graph and searches neighbor by neighbor for a shortest
route. The fallback prevents a crash when no known service keyword is found.

## 9. Reflection

- **Easiest topic:** Basic text normalization and dictionary keyword matching.
- **Most debugging:** Keeping graph names consistent and validating route adjacency.
- **Mid-term improvement:** Add more keyword synonyms and test ambiguous/mixed queries.
