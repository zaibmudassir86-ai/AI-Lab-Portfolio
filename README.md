# Artificial Intelligence Lab Portfolio

A collection of practical assignments for the **BS Artificial Intelligence** course. This repository contains Labs 1 to 8, with each lab kept in its own weekly folder.

**Student:** Syed Mudassir Zaib  
**Course:** Artificial Intelligence Lab, CAI601400  
**GitHub:** [zaibmudassir86-ai](https://github.com/zaibmudassir86-ai)

## Repository overview

| Week | Lab topic | Main work | Folder |
|---|---|---|---|
| 01 | Introduction to AI and paradigms | AI timeline, rule based scholarship checker, Turing Test comparison | [Lab Week 01](Lab%20Week%2001/Lab%2001/) |
| 02 | Intelligent agents and PEAS | Agent percepts, stateful control, environment analysis | [Lab Week 02](Lab%20Week%2002/Lab%2002/) |
| 03 | Uninformed search | BFS, DFS, DLS, IDDFS and UCS | [Lab Week 03](Lab%20Week%2003/Lab%2003/) |
| 04 | Informed search | Heuristics, A*, UCS comparison and heuristic checks | [Lab Week 04](Lab%20Week%2004/Lab%2004/) |
| 05 | Adversarial search | Minimax, Alpha Beta pruning and leaf evaluation counts | [Lab Week 05](Lab%20Week%2005/Lab%2005/) |
| 06 | NLP fundamentals | Tokenization, chunking, TF IDF, sentence embeddings and retrieval | [Lab Week 06](Lab%20Week%2006/Lab%2006/) |
| 07 | Integrated revision | Campus Helpdesk Assistant, keyword matching, BFS, PEAS and tests | [Lab Week 07](Lab%20Week%2007/Lab%2007/) |
| 08 | Mid-term integrated practical | Student Campus Guide, keyword matching, BFS, PEAS and tests | [Lab Week 08](Lab%20Week%2008/Lab%2008/) |

Each lab folder contains its own README, Python source files, supporting data, captured outputs where available, and a report. The [Python task index](TASK_CODE_INDEX.md) maps practical requirements to source files. The portfolio contains 37 Python source files. See [VERIFICATION.md](VERIFICATION.md) for verification notes.

## Quick start

### 1. Get the repository

```bash
git clone https://github.com/zaibmudassir86-ai/AI-Lab-Portfolio.git
cd AI-Lab-Portfolio
```

### 2. Python version

Use Python 3.10 or newer for the full portfolio. Labs 1 to 5 and Labs 7 to 8 use the Python standard library. Lab 6 has additional NLP dependencies.

### 3. Install Lab 6 dependencies

Create and activate a virtual environment from the repository root, then install requirements:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

The sentence embedding model downloads the first time an embedding script runs. It can run on CPU. Do not commit the virtual environment, downloaded model files or private credentials.

## Run Lab 7

Open a terminal in the Lab 7 folder:

```bash
cd "Lab Week 07/Lab 07"
python campus_helpdesk.py
```

Run the sample queries:

```bash
python campus_helpdesk.py --demo
```

Run automated tests:

```bash
python -m unittest -v
```

See the Lab 7 README for details.

## Run Lab 8

Open a terminal in the Lab 8 folder:

```bash
cd "Lab Week 08/Lab 08"
python student_campus_guide.py
```

Run the sample queries and tests:

```bash
python student_campus_guide.py --demo
python -m unittest -v
```

See the Lab 8 README for details.

## Run other labs

Use the README inside each lab folder for its complete run commands and notes. For example, Week 3 search exercises can be run with:

```bash
cd "Lab Week 03/Lab 03"
python lab3_bfs_dfs.py
python lab3_depth_search.py
python lab3_ucs.py
python edge_case_tests.py
```

Interactive programs, such as the FAQ and document chatbots in Lab 6, wait for terminal input.

## Lab 6 notes

Lab 6 compares lexical TF IDF retrieval with a pretrained Sentence Transformers encoder. Its data is synthetic teaching material, not actual university, company or legal policy. The embedding scripts require the dependencies in requirements.txt and access to download the model on first use.

The saved evaluation files distinguish completed TF IDF runs from embedding runs that were not available in the preparation environment. Do not treat a similarity score as proof that a passage is correct or complete.

## Lab 7 notes

Lab 7 is a small rule-based command-line assistant. It cleans student queries, matches keywords to five campus support services and uses BFS on a six-location graph. It is not a trained machine learning model or an official university information service. The report, captured outputs and automated tests are in the Lab 7 folder.

## Lab 8 notes

Lab 8 is a small rule-based Student Campus Guide. It recognizes four services, uses keyword matching and BFS on a six-location graph, and provides a safe fallback for unknown or ambiguous queries. The report, mid-term checklist, captured outputs and automated tests are in the Lab 8 folder.

## Repository contents

```text
.
|-- Lab Week 01/
|   `-- Lab 01/
|-- Lab Week 02/
|   `-- Lab 02/
|-- Lab Week 03/
|   `-- Lab 03/
|-- Lab Week 04/
|   `-- Lab 04/
|-- Lab Week 05/
|   `-- Lab 05/
|-- Lab Week 06/
|   `-- Lab 06/
|-- Lab Week 07/
|   `-- Lab 07/
|-- Lab Week 08/
|   `-- Lab 08/
|-- README.md
|-- TASK_CODE_INDEX.md
|-- NOTICE.md
|-- VERIFICATION.md
|-- requirements.txt
`-- .gitignore
```

## Sources and academic use

The practical tasks follow the course supplied *CAI601400 Artificial Intelligence Lab Manual*. Some exercises adapt the reference procedures supplied in that manual. External technical references are listed in the relevant lab README files. See NOTICE.md for attribution and data notes.

This repository is a student learning portfolio. Review the code, assumptions and source material before reusing it. No license is declared for third party course material.

## Current scope

This repository currently includes Labs 1 to 8. Later labs can be added as new weekly folders while keeping the same structure.
