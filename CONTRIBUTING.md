# Contributing

Thanks for your interest in the AST Security Linter.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python3 -m unittest discover -s tests -v`

## Process

- Open an issue first for new rules or policy changes.
- Security fixes need a bypass test first: a test that fails before the fix and passes after it.
- Keep runtime dependencies at zero unless there is a strong reason.
- One focused change per pull request, with test output in the description.
