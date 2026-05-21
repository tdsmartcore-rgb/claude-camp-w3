# CSV Student Data Analyzer

A simple Python script that reads student data from a CSV file, analyzes it, and saves the results as a JSON report.

---

## Project Structure

```
project/
├── students.csv        # Student data
├── analyzer.py         # Main program
├── test_analyzer.py    # pytest test file
└── report.json         # Generated after running the program
```

---

## What It Does

- Reads student data from `students.csv`
- Analyzes:
  - Total number of students
  - Student count by country
  - Completion rate
- Saves the results to `report.json`

---

## Setup

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install pandas pytest
```

---

## How to Run

```bash
# Run the main program
python3 analyzer.py

# Run tests
python3 -m pytest test_analyzer.py -v
```

---

## Tech Stack

- Python 3
- Pandas
- pytest
