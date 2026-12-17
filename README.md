# Simple Calculator 🧮

Python me bana ek simple command-line calculator jo do numbers par basic operations karta hai.

## Features

- Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`)
- Decimal numbers support
- Result clean dikhta hai (`7.0` ki jagah `7`)
- Division by zero aur galat input ko handle karta hai

## Requirements

- Python 3.6 ya usse upar

## Kaise chalayein

```bash
git clone https://github.com/YOUR_USERNAME/simple-calculator.git
cd simple-calculator
python calculator.py
```

## Example

```
----------Simple Calculator----------
Enter first number: 10
Enter second number: 4
Enter operator (+, -, *, /): /
Equation : 10 / 4
Result : 2.5
```

## Error Handling

| Situation | Output |
|-----------|--------|
| Zero se divide | `Division by zero is not defined` |
| Galat operator | `Invalid operator, please use +, -, *, /` |
| Number ki jagah text | `Invalid input 😔, please enter valid input 🙏` |

## Author

Made by **YOUR_NAME**
