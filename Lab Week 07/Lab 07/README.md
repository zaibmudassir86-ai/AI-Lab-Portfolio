# Lab 7: Revision of Labs 1 to 6

**Project:** Campus Helpdesk Assistant  
**Student:** Syed Mudassir Zaib  
**Course:** CAI601400, Artificial Intelligence Lab

## Objective

Build a command-line assistant that accepts a student query, cleans and tokenizes it, identifies a support topic with transparent keyword rules, and uses Breadth-First Search (BFS) to find a route from the Helpdesk to the relevant campus office.

## Files

- \`campus_helpdesk.py\`: program, graph, keyword rules, BFS, PEAS comments and demo mode.
- \`test_campus_helpdesk.py\`: automated tests for text processing, classification, BFS and fallback.
- \`report.md\`: PEAS table, environment assumptions, previous-lab concept mapping and reflection.
- \`outputs/demo_output.txt\`: captured output for three known queries and one unknown query.
- \`outputs/test_results.txt\`: captured automated test results.

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run the assistant

Open a terminal in this folder:

\`\`\`bash
python campus_helpdesk.py
\`\`\`

Enter a student question. Type \`quit\` or \`exit\` to close the program.

## Run the demonstration

\`\`\`bash
python campus_helpdesk.py --demo
\`\`\`

The demo runs three known queries and one unknown query.

## Run tests

\`\`\`bash
python -m unittest -v
\`\`\`

## Campus graph

The undirected graph contains six locations: Helpdesk, Administration Office, Admission Office, Examination Office, Accounts Office and IT Department. BFS finds a route with the minimum number of edges because all connections are treated as equal cost.

## Limitations and responsible use

This is a small rule-based classroom demonstration, not a trained machine learning model and not an official university information service. It only recognizes the keywords included in its rules. A query may be misunderstood or may match an unintended topic. Students should confirm requirements, fees, deadlines and other important information with authorized university staff. The program does not request or store personal information.
