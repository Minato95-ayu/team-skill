---
name: code-check
description: Rechecks existing code for bugs, security and waste. Use when asked to check, review or clean code.
---
1. Run `git status`. Check only changed files; whole project only if asked.
2. Fast tools first, those that fit the language:
   ruff check . | npx @biomejs/biome check . | gitleaks dir . |
   semgrep scan --config auto | npm audit | pip-audit
3. Run existing tests.
4. Then read the flagged and changed code: logic bugs, missing error
   handling, duplicate or unused code, slow loops and queries.
5. Report: severity | file:line | problem | proof | fix.
6. Fix only after I say yes. One fix, then rerun tests.
Missing tool = write "not checked". Never say "no bugs".
