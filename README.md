# Python Learning Projects

Three Python projects built during a 2-week learning journey, covering file I/O, CLI interaction, data validation, string manipulation, and unit testing.

---

## Projects

### 1. CSV Student Data Analyzer
Reads a CSV file of student data, calculates statistics, and outputs a summary report.

**Key concepts:** `csv` module, data aggregation, file I/O, pytest

```bash
python3 analyzer.py
```

---

### 2. JSON Config File Reader
A command-line tool to read and modify a JSON configuration file with data validation.

**Key concepts:** `json` module, `os` module, exception handling, input validation, CLI interaction

```bash
python3 config_manager.py
```

Supported settings:

| Setting   | Allowed Values               |
|-----------|------------------------------|
| theme     | `light`, `dark`, `system`    |
| language  | `en`, `zh-CN`, `fr`, `de`    |
| font_size | Integer between `8` and `32` |

---

### 3. String Utils Library
A string utility library with three functions and a full pytest test suite.

**Key concepts:** string methods, list slicing, TDD, pytest

```python
from string_utils import reverse_words, count_vowels, is_palindrome

reverse_words("Hello World")  # → "World Hello"
count_vowels("Hello")         # → 2
is_palindrome("racecar")      # → True
```

---

## Getting Started

**1. Clone the repository**
```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install pytest
```

**4. Run all tests**
```bash
pytest -v
```

---

## Test Summary

| Project | Test File | Tests |
|---------|-----------|-------|
| CSV Student Analyzer | `test_analyzer.py` | ✅ |
| JSON Config Reader | `test_config_manager.py` | 25 ✅ |
| String Utils Library | `test_string_utils.py` | 20 ✅ |

---

## Tech Stack

- Python 3.14
- `json`, `csv`, `os` — built-in modules
- `pytest` — test framework
