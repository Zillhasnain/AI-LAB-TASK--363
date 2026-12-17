# Week 8 - Student Campus Guide

This is the completed AI Lab 8 integrated Python practical. The program accepts a student
query, normalizes and tokenizes it, identifies a campus service using keyword rules, and
uses breadth-first search (BFS) to find a route from the Helpdesk.

## Files

- `campus_guide.py` - complete runnable program
- `test_campus_guide.py` - unit tests for NLP, BFS, recognized queries, and fallback
- `REPORT.md` - PEAS, graph, concepts, test evidence, and revision checklist

## Run the program

```bash
python3 campus_guide.py
```

Example:

```text
Student Campus Guide
Type a campus service query, or 'quit' to exit.

Your query: I need help with the library
The Library provides books, borrowing, and study spaces.
Route: Helpdesk -> Library
BFS visited: Helpdesk -> Library
```

One query can also be passed directly:

```bash
python3 campus_guide.py "Where is the registration office?"
```

Run all required sample outputs:

```bash
python3 campus_guide.py --examples
```

## Sample Output

![Student Campus Guide sample output](assets/campus-guide-output.png)

Run tests:

```bash
python3 -m unittest -v
```
