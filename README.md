# cli-calculator

[![CI](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml)

https://github.com/user-attachments/assets/df0fcb95-c91d-4ed3-8fb6-b01b0714d21f

[Watch the 8 second promo](promo/promo.mp4)

![Synthetic screenshot of cli-calculator interactive mode with fictional examples](screenshots/interactive-mode.png)

![Synthetic screenshot of cli-calculator command-line mode and supported operations](screenshots/command-line-mode.png)

A minimalist command-line calculator app.

## Installation

```bash
pip install .
```

This provides a `cli-calculator` command. You can also run it without
installing, as `python calculator.py`.

## Usage

**Interactive mode:**
```bash
cli-calculator
```

**Command-line mode:**
```bash
cli-calculator "2 + 2"
cli-calculator "10 * (5 + 3)"
cli-calculator 15 / 3
```

## Supported Operations

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Parentheses: `()`
- Decimals: `.`

## Development

Expressions are evaluated with a safe AST-based parser, not `eval`.
Only the operations listed above are accepted; anything else is
rejected with an error.

Run the tests:

```bash
python3 -m unittest -v
```

CI runs the test suite on every push and pull request.

## Examples

```
> 2 + 2
= 4

> 10 * (5 + 3)
= 80

> 15 / 3
= 5.0
```

## Architecture

```mermaid
flowchart TD
    A["Command argument or interactive expression"] --> B["calculator.py: parse expression with Python AST"]
    B --> C["Evaluate supported numeric nodes and operators"]
    C --> D["Print result or error"]
```

## Local setup

```mermaid
flowchart TD
    A["Python 3.10 or newer"] --> B["python calculator.py"]
    A --> C["pip install ."]
    C --> D["cli-calculator command"]
    A --> E["python -m unittest -v"]
```
