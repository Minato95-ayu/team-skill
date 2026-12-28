# Knowledge store

Put trusted notes here as `.md` or `.txt` files (one topic per file). `kb.py` indexes them into `kb.db` — local, offline, free, no API calls. `kb.db` is gitignored; rebuild it anytime with `add`.

```
python kb.py add knowledge
python kb.py find <words>
```

## What to keep here

- 5-10 good sources for the project you are working on — not "all book knowledge".
- **Books:** free or self-bought only (OpenStax, authors' free online books). Check the license. No pirated copies.
- **Papers:** arXiv. **Docs:** official sites.
- The script reads only `.md` and `.txt` — convert PDFs to text first.
- When you learn something, save it as `knowledge/<topic>.md` with the source URL and date.
