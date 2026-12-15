# Lab 8: Mid-Term Preparation, Integrated Practical

**Project:** Student Campus Guide  
**Student:** Syed Mudassir Zaib  
**Course:** CAI601400, Artificial Intelligence Lab

## Objective
Build a command-line campus guide that cleans a student query, identifies one of four campus services with keyword rules, and uses BFS to find a route from the Helpdesk.

## Files
- student_campus_guide.py: runnable program, graph, keyword rules, NLP processing, BFS, PEAS comments and interactive mode.
- test_student_campus_guide.py: six automated tests.
- report.md: PEAS, environment, graph, NLP, BFS, mapping to Labs 1 to 7, tests and limitations.
- MIDTERM_CHECKLIST.md: revision checklist for viva and mid-term preparation.
- campus_graph.txt: text map of the campus.
- outputs/demo_output.txt: output for three recognized queries and one unknown query.
- outputs/test_results.txt: captured automated test results.

## Requirements
Python 3.10 or newer. No third-party packages are required.

## Run interactively
```bash
python student_campus_guide.py
```
Ask about the library, registration, fees, or IT support. Type quit or exit to close.

## Run the demo and tests
```bash
python student_campus_guide.py --demo
python -m unittest -v
```

The graph has six locations and four recognized services: Library, Registration Office, Accounts Office, and IT Department. All edges have equal cost, so BFS returns a route with the minimum number of edges.

## Limitations
This is a rule-based classroom demonstration, not a trained machine learning model or official university information service. It only recognizes listed keywords. Unknown or equally matched queries use a safe Helpdesk fallback. Confirm fees, deadlines, opening hours, and official requirements with authorized staff.
