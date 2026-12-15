# Lab 7 Report: Integrated Campus Helpdesk Assistant

**Student:** Syed Mudassir Zaib  
**Roll Number:** SU92-BSAIM-F25-232  
**Course:** CAI601400, Artificial Intelligence Lab  
**Lab:** 7, Revision of Labs 1 to 6

## 1. Objective

The objective was to revise AI concepts from Labs 1 to 6 by building one small integrated program. The Campus Helpdesk Assistant accepts a student's question, cleans and tokenizes the text, classifies the topic with keyword rules, searches a campus support graph using BFS, and prints a destination, route and basic guidance.

## 2. PEAS specification

| PEAS element | Description |
|---|---|
| Performance measure | Identify a relevant support office, return a valid shortest route, provide a clear response, and safely handle unknown queries. |
| Environment | A fixed campus support map with six locations and student questions entered in text form. |
| Actuators | Terminal output showing the detected service, BFS route, search trace and guidance message. |
| Sensors | The text query typed by the student. |

## 3. Environment properties

- **Partially observable:** The assistant only receives the words typed by the student. It cannot see the student's full situation, university records or current office policies.
- **Deterministic under the program assumptions:** The graph and keyword rules are fixed. The same input produces the same classification and route.
- **Discrete:** Locations, graph connections, tokens and topic labels are represented as separate values.
- **Static:** The campus graph does not change while the program is running.

These properties describe the simplified program environment, not a complete real university.

## 4. Campus support graph

The program uses an undirected graph with these connections:

- Helpdesk: Administration Office, Admission Office
- Administration Office: Helpdesk, Examination Office, Accounts Office
- Admission Office: Helpdesk, Accounts Office
- Examination Office: Administration Office, IT Department
- Accounts Office: Administration Office, Admission Office, IT Department
- IT Department: Examination Office, Accounts Office

Every edge has equal cost. BFS is suitable because it finds a route with the minimum number of edges in an unweighted graph.

## 5. NLP processing and classification

The \`clean_and_tokenize()\` function converts text to lowercase, extracts alphanumeric words and removes a small list of common words. The \`classify_query()\` function compares the remaining tokens with predefined keyword sets for five services. This is rule-based keyword matching. It is not machine learning and does not learn from examples.

## 6. BFS method

BFS uses a queue and a visited set. It starts from the Helpdesk, removes the oldest path from the queue, checks its final location, and adds unvisited neighbouring locations. When the destination is reached, the function returns the path and a trace of visited locations. Since all edges have equal cost, the returned route has the fewest edges.

## 7. Sample verification

| Student query | Detected service | Route |
|---|---|---|
| Where can I get help with registration? | Admission Office | Helpdesk → Admission Office |
| How do I pay my semester fee voucher? | Accounts Office | Helpdesk → Administration Office → Accounts Office |
| Where can I ask about my exam result? | Examination Office | Helpdesk → Administration Office → Examination Office |
| Can you tell me about the university swimming pool? | Unknown | No route searched; safe fallback shown |

The complete terminal output is saved in \`outputs/demo_output.txt\`. Automated checks are saved in \`outputs/test_results.txt\`.

## 8. Mapping to Labs 1 to 6

| Previous lab | Concept revised | Use in this project |
|---|---|---|
| Lab 1: AI paradigms | Rule-based AI and explicit rules | Keyword rules map student queries to support services. The program is rule-based, not a trained data-driven model. |
| Lab 2: Intelligent agents and PEAS | Agent inputs, outputs, performance and environment | The student query is the percept, terminal guidance is the action, and the PEAS specification describes the agent. |
| Lab 3: Uninformed search | Breadth-First Search | BFS finds the route from Helpdesk to the selected office. |
| Lab 4: Informed search | Heuristics and A* | Reviewed as a search concept. A* is not needed because this graph has equal-cost edges and no heuristic requirement. |
| Lab 5: Adversarial search | Minimax and Alpha-Beta pruning | Reviewed as decision-search concepts. They are not suitable for this helpdesk routing problem because there is no opponent or game tree. |
| Lab 6: NLP fundamentals | Tokenization and text processing | The query is cleaned, tokenized and matched against service keywords. |

## 9. Limitations and responsibility

The assistant recognizes only the keywords written in its rules. It may fail on spelling mistakes, unfamiliar wording or queries containing multiple topics. Its messages are general directions only. It does not access university systems and must not be treated as authoritative university advice. Students should confirm important details with authorized staff. The program does not ask for or store personal information.

## 10. Reflection

**What did I learn?** I learned how a simple intelligent agent can combine text processing, explicit rules and graph search in one program.

**How can I apply this?** The same basic design can be used for a small information desk, library guide or support ticket router, provided that its limits are made clear.

**What failed or surprised me?** A keyword system can return a useful result for a short query, but it cannot understand meaning in the same way as a language model. The order of keyword rules also matters if a query contains words from more than one topic.

**What would I improve?** I would add more tested examples, handle spelling variations, support multiple-topic queries and connect the system to verified university information only with permission.

## 11. Conclusion

The integrated program meets the main Lab 7 practical outcome: it accepts student queries, performs basic text cleaning and keyword classification, searches a six-location support graph with BFS, prints a route and response, and safely handles an unknown query. Its outputs and automated tests are included with the submission.
