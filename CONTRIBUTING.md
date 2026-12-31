# Contributing

Contributions are welcome, from a fixed typo to a new lab step. You do not need an Azure subscription for most of them.

## Good ways to help

- **Run a lab and report what happened.** The labs have not yet been run end to end in a live Azure subscription, so this is the most useful thing you can do. Use the "Lab problem" form if a step fails.
- Correct something that has changed in Azure, with a link to the documentation.
- Make an explanation clearer, or add a row to a troubleshooting table.
- Add an evaluation question, an attack example or a test.

For a new module or a large change, open an issue first so that we can agree on the approach.

## Make a change

1. Fork the repository and clone your fork.
2. Install the tools:
```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"
```
3. Create a branch and make your change.
4. Run the checks:
```bash
ruff check . && ruff format --check . && pytest && python scripts/validate_repo.py
```
5. If you changed a Bicep template, check that too:
```bash
for file in infra/{main,budget,gateway}.bicep; do az bicep build --file "$file" --stdout > /dev/null; done
```
6. Open a pull request against `main`. The same checks run there. A maintainer may need to approve the run for your first pull request.

## Conventions

- One topic per pull request.
- Every module keeps the same eight guide files. `scripts/validate_repo.py` checks this.
- Add or change a test when you change behaviour in `src`. Tests must run without an Azure subscription.
- Write short sentences in plain English, and say what a design does not protect against.
- If a step creates something that costs money, say so and add its cleanup.
- Leave `proof-of-execution.md` as a blank template. Keep your own results in your fork.

## Never include

- Keys, tokens, passwords or `.env` files
- Real subscription and tenant IDs, email addresses or personal data
- Company documents or text you do not have the right to share

## Security problems

Do not put details of a vulnerability in a public issue. Use [private reporting](https://github.com/joinsslabs/azure-ai-engineering-labs/security/advisories/new). If that page is not available, open an issue that only asks for a private contact.

## License

By contributing, you agree that your contribution is released under the [MIT License](LICENSE). Please be kind and assume good intent in discussions.
