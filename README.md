# cli-calculator

[![CI](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml)

A minimalist command-line calculator app.

## Usage

**Interactive mode:**
```bash
python calculator.py
```

**Command-line mode:**
```bash
python calculator.py "2 + 2"
python calculator.py "10 * (5 + 3)"
python calculator.py 15 / 3
```

## Supported Operations

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Parentheses: `()`
- Decimals: `.`

## Tests

```bash
python3 -m unittest -v
```

Expressions are evaluated with a safe AST-based parser, not `eval`.
Only the operations listed above are accepted; anything else is
rejected with an error.

## Examples

```
> 2 + 2
= 4

> 10 * (5 + 3)
= 80

> 15 / 3
= 5.0
```
