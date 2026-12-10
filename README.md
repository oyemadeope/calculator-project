# Object-Oriented Calculator

An extensible Python calculator using a `Calculator` class and an operations dictionary.

## Layout

```text
calculator-project/
├── calculator.py       # Calculator class, operations, and interactive program
├── test_calculator.py   # Automated tests
├── requirements.txt    # Test dependency
└── .gitignore
```

## Run

```bash
python calculator.py
```

## Test

```bash
python -m pip install -r requirements.txt
python -m pytest
```

Supported operations are `+`, `-`, `*`, `/`, `**`, `sqrt`, and `log`.
