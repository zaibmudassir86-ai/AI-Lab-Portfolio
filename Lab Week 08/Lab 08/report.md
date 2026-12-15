# Lab 8 Report: Student Campus Guide

**Student:** Syed Mudassir Zaib  
**Roll Number:** SU92-BSAIM-F25-232  
**Course:** CAI601400, Artificial Intelligence Lab  
**Lab:** 8, Mid-Term Preparation, Integrated Practical

## 1. Objective
Revise Labs 1 to 7 by building an integrated program. It accepts a student query, cleans and tokenizes it, identifies a service through keyword rules, searches a campus graph using BFS, and displays a route and guidance.

## 2. Problem statement
A student may need help with the library, registration, fee payment, or an IT issue. The program identifies the likely service, finds a route from the Helpdesk, and prints basic guidance. Unknown or unclear queries receive a safe fallback.

## 3. PEAS specification

| PEAS element | Description |
|---|---|
| Performance measure | Identify the correct service, return a valid shortest route, provide a clear response, and handle unknown or ambiguous queries safely. |
| Environment | A fixed campus map with six locations and student queries entered as text. |
| Actuators | Terminal output showing tokens, detected service, BFS route, search trace, and guidance. |
| Sensors | The text query typed by the student. |

## 4. Environment properties
- **Partially observable:** The program only receives the words entered by the student. It cannot see the student's full situation, university records, or live office information.
- **Deterministic:** The graph and keyword rules are fixed. The same query produces the same result under the same program version.
- **Discrete:** Locations, tokens, services, and graph connections are separate values.
- **Static:** The campus graph does not change while the program runs.

These properties describe the simplified classroom environment, not a complete real university.

## 5. Campus graph
The undirected graph contains six nodes and these connections:
- Helpdesk: Administration Office, Library
- Administration Office: Helpdesk, Registration Office, Accounts Office
- Library: Helpdesk, IT Department
- Registration Office: Administration Office, Accounts Office
- Accounts Office: Administration Office, Registration Office, IT Department
- IT Department: Library, Accounts Office

All connections have equal cost. BFS is suitable because it finds a route with the minimum number of edges in an unweighted graph.

```text
Helpdesk -- Administration Office -- Registration Office
   |                 |                         |
 Library             |                    Accounts Office
   |                                       /
 IT Department ---------------------------/
```

The graph is stored as a Python dictionary. Each edge is listed in both directions.

## 6. NLP text processing and keyword rules
The clean_and_tokenize() function converts text to lowercase, extracts words and numbers, removes punctuation, and filters common words. The classify_query() function counts keyword matches for each service.

| Service | Example keywords |
|---|---|
| Library | library, book, borrow, return, reading |
| Registration Office | registration, register, enrollment, course, semester |
| Accounts Office | fee, payment, pay, voucher, dues, scholarship |
| IT Department | wifi, internet, password, login, portal, LMS |

The program selects the service with the highest positive keyword score. If no keyword matches, or two services have the same highest score, it returns an unknown result and uses the fallback. This is rule-based matching, not machine learning or full natural language understanding.

## 7. BFS algorithm
BFS uses a first-in, first-out queue and a visited set. It starts at the Helpdesk, removes the oldest path, checks its final location, and adds paths to unvisited neighbours. When it reaches the destination, it returns the route and visited-node trace. Since all edges have equal cost, BFS finds a path with the fewest edges.

## 8. Sample test cases

| Student query | Detected service | Route/result |
|---|---|---|
| I need help finding a book in the library | Library | Helpdesk → Library |
| Where is the registration office for semester enrollment? | Registration Office | Helpdesk → Administration Office → Registration Office |
| How can I pay my semester fee voucher? | Accounts Office | Helpdesk → Administration Office → Accounts Office |
| Can you tell me the campus swimming pool timings? | Unknown | No route searched; safe fallback shown |

Full output is saved in outputs/demo_output.txt.

## 9. Mapping to Labs 1 to 7

| Previous lab | Concept revised | Use in this project |
|---|---|---|
| Lab 1: AI paradigms | Rule-based AI and explicit rules | Fixed keyword rules map student requests to services. This is not a trained data-driven model. |
| Lab 2: Intelligent agents and PEAS | Agent inputs, outputs, performance, and environment | The student query is the percept, terminal guidance is the action, and PEAS describes the agent. |
| Lab 3: Uninformed search | Breadth-First Search | BFS finds the route from Helpdesk to the selected service. |
| Lab 4: Informed search | Heuristics and A* | Reviewed as a search concept. A* is not required because the graph has equal-cost edges and no heuristic. |
| Lab 5: Adversarial search | Minimax and Alpha-Beta pruning | Reviewed as decision-search concepts. They are not suitable because this task has no opponent or game tree. |
| Lab 6: NLP fundamentals | Tokenization and text processing | The query is normalized, tokenized, and matched with service keywords. |
| Lab 7: Integrated revision | Rule-based agent, PEAS, graph search, NLP, and fallback | Lab 8 applies the same ideas to a new campus guide scenario and adds explicit handling of ambiguous matches. |

## 10. Automated testing
The test file contains six tests:
1. Text cleaning and tokenization.
2. Recognition of all four service categories.
3. BFS route validity and shortest route for IT Department.
4. Safe fallback for an unknown query.
5. Safe fallback for an ambiguous query.
6. Symmetry of graph connections.

Run: python -m unittest -v

All six tests passed in the recorded run. Results are saved in outputs/test_results.txt.

## 11. Limitations and responsible use
The program only recognizes keywords written in its rules. It does not learn from data, access a live campus map, check office hours, or connect to university databases. If wording does not match, the program may not recognize the query. It uses a safe fallback rather than guessing. Confirm fees, deadlines, office hours, and official requirements with authorized staff. No personal information is requested or stored.

## 12. Conclusion
The Student Campus Guide demonstrates a simple intelligent agent combining PEAS, a partially observable environment, basic NLP, rule-based classification, graph representation, and BFS. It returns routes for recognized services and handles unknown or ambiguous input safely.

## 13. Reflection
- The easiest part was the keyword dictionary because each service has a small set of clear words.
- The part needing careful testing was query classification when a query contained words from two services.
- Before the mid-term, I should practise tracing the BFS queue by hand and explaining why BFS gives a shortest route in an unweighted graph.
