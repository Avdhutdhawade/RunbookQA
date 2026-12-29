"""In-memory paragraph index for local Markdown runbooks."""
from pathlib import Path
import re
import sqlite3

ROOT = Path(__file__).resolve().parent
STOP = set("""a an the can how what why which where is are was to in on i when should do
does for but if my at with after be before and of this that from about me it has
have us help or as still would will tell explain please getting you""".split())

def tokens(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]

def passages():
    for file in sorted((ROOT / 'notes').glob('*.md')):
        sections = re.split(r'^##[ \t]+', file.read_text(encoding='utf-8'), flags=re.M)
        for part in sections:
            title, _, body = part.strip().partition('\n')
            if body.strip():
                slug = re.sub('[^a-z0-9]+', '-', title.lower()).strip('-')
                yield dict(id=file.stem + '/' + slug, title=title, body=body.strip()[:2400])

def search(query, mode='bm25', k=3):
    words = list(dict.fromkeys(tokens(query)))[:40]
    if not words:
        return []
    docs = list(passages())
    if mode == 'overlap':
        def count(d):
            return len(set(words).intersection(tokens(d['title']+' '+d['body'])))
        return sorted((d for d in docs if count(d)), key=count, reverse=True)[:k]
    # Rebuild to pick up edits in this small demo corpus. Bind the query as data.
    db = sqlite3.connect(':memory:')
    try:
        db.execute("CREATE VIRTUAL TABLE notes USING fts5(title,body, tokenize='porter unicode61')")
        db.executemany('INSERT INTO notes(title,body) VALUES (:title,:body)', docs)
        expr = ' OR '.join('"'+word+'"' for word in words)
        rows = db.execute('''SELECT rowid FROM notes WHERE notes MATCH ?
                             ORDER BY bm25(notes, 3.0, 1.0), rowid LIMIT ?''', (expr,k))
        return [docs[row[0]-1] for row in rows]
    finally:
        db.close()
