# 🐍 Python Engineering Lab

A structured collection of core Python utilities and standalone CLI tools built from scratch using only Python's standard library—no external dependencies required.

---

## 📂 Repository Structure

```text
python-engineering-lab/
├── README.md
├── 01-core-engineering/
│   └── number_systems_coa.py
└── projects/
    ├── github_profile_fetcher.py
    ├── smart_file_organizer.py
    └── password_entropy_auditor.py
```

---

## 🚀 Featured Modules & Mini-Projects

| File | What It Does | Key Python Concepts |
| :--- | :--- | :--- |
| `projects/github_profile_fetcher.py` | Pulls live profile info, stats, and recently updated repos for any GitHub username | `urllib.request`, REST APIs, `json`, error handling |
| `projects/smart_file_organizer.py` | Sorts files in a folder into categorized subfolders with a `--dry-run` preview flag | `pathlib`, `shutil`, `argparse`, filesystem automation |
| `projects/password_entropy_auditor.py` | Calculates password entropy in bits, rates strength, and generates secure passwords | `secrets`, `math`, `string`, security basics |
| `01-core-engineering/number_systems_coa.py` | Converts decimal integers to Binary, Octal, Hex, and 8-bit two's complement | Base conversion, bitwise formatting, modular functions |

---

## ⚙️ How to Run

```bash
git clone [https://github.com/Soham-Dhakate/python-engineering-lab.git](https://github.com/Soham-Dhakate/python-engineering-lab.git)
cd python-engineering-lab
python3 projects/github_profile_fetcher.py
```
