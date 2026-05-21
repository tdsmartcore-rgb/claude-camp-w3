# JSON Config File Reader

A command-line tool to read and modify a JSON configuration file with data validation.

---

## Features

- Read settings from `config.json` (theme, language, font size)
- Display current configuration in a formatted layout
- Modify any setting via the command line
- Data validation (e.g. font size must be between 8 and 32)
- Auto-creates a default config file if none exists

---

## Project Structure

```
├── config_manager.py       # Main program
├── test_config_manager.py  # pytest test suite
├── config.json             # Configuration file (auto-created)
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

**4. Run the program**
```bash
python3 config_manager.py
```

---

## Usage

```
========== current configuration ==========
  1. Theme      : light
  2. Language   : en
  3. Font Size  : 14
================================

  1. Modify Configuration
  2. Exit

  Please choose an action (1/2):
```

---

## Validation Rules

| Setting   | Allowed Values                  |
|-----------|---------------------------------|
| theme     | `light`, `dark`, `system`       |
| language  | `en`, `zh-CN`, `fr`, `de`       |
| font_size | Integer between `8` and `32`    |

---

## Running Tests

```bash
pytest test_config_manager.py -v
```

25 tests covering `save_config`, `load_config`, `display_config`, `validate_value`, and `modify_config`.

---

## Tech Stack

- Python 3.14
- `json` — built-in JSON parser
- `os` — file path handling
- `pytest` — test framework
