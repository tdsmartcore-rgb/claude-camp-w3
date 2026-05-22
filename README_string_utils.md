# String Utils Library

A Python string utility library with three functions and a full pytest test suite.

---

## Features

- **reverse_words** — Reverse the order of words in a string
- **count_vowels** — Count the number of vowel characters in a string
- **is_palindrome** — Check whether a string reads the same forwards and backwards

---

## Project Structure

```
├── string_utils.py       # Three utility functions
├── test_string_utils.py  # pytest test suite (20 tests)
└── README.md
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

---

## Usage

```python
from string_utils import reverse_words, count_vowels, is_palindrome

reverse_words("Hello World")   # → "World Hello"
count_vowels("Hello")          # → 2
is_palindrome("racecar")       # → True
```

---

## Function Details

### `reverse_words(s)`
Reverses the order of words in a string. Handles multiple spaces automatically.
```python
reverse_words("A B C")         # → "C B A"
reverse_words("Hello  World")  # → "World Hello"
```

### `count_vowels(s)`
Counts vowels (a, e, i, o, u) in a string. Case-insensitive.
```python
count_vowels("HELLO")   # → 2
count_vowels("rhythm")  # → 0
```

### `is_palindrome(s)`
Checks if a string is a palindrome. Ignores case and spaces.
```python
is_palindrome("Racecar")   # → True
is_palindrome("race car")  # → True
is_palindrome("hello")     # → False
```

---

## Running Tests

```bash
pytest test_string_utils.py -v
```

20 tests across three test classes: `TestReverseWords`, `TestCountVowels`, and `TestIsPalindrome`.

---

## Tech Stack

- Python 3.14
- `pytest` — test framework
