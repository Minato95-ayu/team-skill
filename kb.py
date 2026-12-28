import re, sqlite3, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

db = sqlite3.connect("kb.db")

def build(folder):
    # Rebuild from scratch so deleted or edited files never leave stale text behind
    db.execute("DROP TABLE IF EXISTS docs")
    db.execute("CREATE VIRTUAL TABLE docs USING fts5(path UNINDEXED, part UNINDEXED, body)")
    for p in Path(folder).rglob("*"):
        if p.suffix.lower() in {".md", ".txt"}:
            text = p.read_text(encoding="utf-8-sig", errors="ignore")
            for i in range(0, len(text), 1500):
                db.execute("INSERT INTO docs VALUES (?,?,?)",
                           (str(p), i // 1500 + 1, text[i:i + 1500]))
    db.commit()

def search(query):
    words = " OR ".join(f'"{w}"' for w in re.findall(r"\w+", query))
    if not words:
        return []
    return db.execute("SELECT path, part, snippet(docs, 2, '', '', ' ... ', 40) "
                      "FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT 5",
                      (words,)).fetchall()

if len(sys.argv) < 3 or sys.argv[1] not in ("add", "find"):
    sys.exit("use: python kb.py add <folder>  |  python kb.py find <words>")
if sys.argv[1] == "add":
    build(sys.argv[2])
    print("indexed")
else:
    for path, part, text in search(" ".join(sys.argv[2:])):
        print(f"{path} (part {part}): {text}")
