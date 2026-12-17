# cli-calculator

[![CI](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/ionisingTuna/cli-calculator/actions/workflows/ci.yml)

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
