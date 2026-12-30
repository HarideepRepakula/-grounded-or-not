# Grounded or Not — Claim Groundedness Checker

## Overview

This Python tool checks each sentence in an AI-generated answer against a supplied reference document using deterministic, exact matching after normalization.

## Features

- Sentence-level `SUPPORTED` or `UNSUPPORTED` verdicts
- JSON output with the original claim and matching reference sentence as evidence
- No paid APIs, API keys, or external runtime dependencies

## How it works

1. Split both inputs at whitespace following a period, question mark, or exclamation mark.
2. Lowercase each sentence, trim and collapse whitespace, and remove trailing `.`, `?`, and `!` characters. Skip empty results.
3. Build a dictionary mapping each normalized reference sentence to its first original occurrence.
4. Look up each normalized answer sentence as a complete dictionary key.
5. Return `SUPPORTED` with the original evidence for a match, or `UNSUPPORTED` with `null` evidence otherwise.

## Project structure

```text
grounded-or-not/
├── .gitignore
├── README.md
├── checker.py
├── main.py
├── requirements.txt
├── examples/
│   ├── supported.json
│   ├── unsupported.json
│   └── mixed.json
└── tests/
    └── test_checker.py
```

## Installation

Python 3 is required. The CLI uses only the standard library. To run the automated tests, install pytest from the project root.

```sh
python -m pip install -r requirements.txt
```

## Usage

Run this command from the project root.

```sh
python main.py --reference "Delivery is free." --answer "Delivery is free. Refunds take 7 days."
```

```json
[
    {
        "claim": "Delivery is free.",
        "verdict": "SUPPORTED",
        "evidence": "Delivery is free."
    },
    {
        "claim": "Refunds take 7 days.",
        "verdict": "UNSUPPORTED",
        "evidence": null
    }
]
```

## Examples

Each file in `examples/` contains a reference, an answer, and expected results.

- **Banking** (`supported.json`) covers two matching ATM policy claims.
- **Technology** (`unsupported.json`) changes the subscription price and trial length and adds an unmentioned support schedule.
- **Food delivery** (`mixed.json`) combines matching delivery and refund terms with an altered cancellation window and an unmentioned discount.

## Automated testing

```sh
python -m pytest -v
```

Verified result: **3 passed**. The tests check all three example files, a changed number, and a negated claim.

## Limitations

`UNSUPPORTED` means no exact normalized match was found. The claim may still be true.

- Semantic paraphrases may be rejected.
- Compound claims remain a single sentence, even when separate reference sentences support each fact.
- Abbreviations such as `Dr.` can cause incorrect sentence splits.
- Questions may be treated as factual claims.

## Future improvement

A proposed fallback would use a local Natural Language Inference (NLI) model to check whether the reference entails claims that fail exact matching. This is not implemented.

## AI coding assistant usage

Codex assisted with planning, implementation, automated tests, and failure analysis. ChatGPT provided guidance and helped draft the examples. I controlled the project scope, reviewed the implementation, and independently ran the verification commands.
