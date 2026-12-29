"""
Lesson 2: Chunking (Test Failure Assistant)

Goal : split bugs.txt into small pieces (chunks), so that RAG can
       fetch only the bug it needs.
Shows: 1. Cutting by size breaks a bug in the middle (bad).
       2. Cutting by blank line keeps one full bug per chunk (good).
Tests: every chunk must have a bug ID, a root cause and a fix.
"""

# Path helps us work with files
from pathlib import Path


def load_text(file_name):
    """Read a file and return all its content as one string."""
    # Path(file_name) -> points to the file
    # .read_text()    -> opens it, reads everything, closes it
    # encoding        -> reads special characters correctly
    return Path(file_name).read_text(encoding="utf-8")


def chunk_by_size(text, size):
    """BAD WAY: cut the text after every 'size' characters."""
    # i goes 0, 100, 200... and each piece is 'size' characters long
    return [text[i:i + size] for i in range(0, len(text), size)]


def chunk_by_bug(text):
    """GOOD WAY: cut at blank lines, so one chunk = one full bug."""
    # split("\n\n") -> cut wherever there is a blank line
    # strip()       -> remove extra spaces and new lines at the ends
    # if ...        -> skip empty pieces
    # ★ KEY LOGIC: one bug = one chunk
    return [part.strip() for part in text.split("\n\n") if part.strip()]


# ---------- Step 1: read the file ----------
text = load_text("bugs.txt")

# ---------- Step 2: create chunks in both ways ----------
by_size = chunk_by_size(text, 100)
by_bug = chunk_by_bug(text)

# ---------- Step 3: print and compare ----------
print("BY SIZE:", len(by_size))   # len() gives the number of chunks
print(by_size[0])                 # [0] is the first chunk
print("BY BUG:", len(by_bug))
print(by_bug[0])

# ---------- Step 4: test the chunks ----------
assert len(by_bug) == 5           # the file has 5 bugs

for chunk in by_bug:              # take one chunk at a time
    assert chunk.startswith("BUG-")   # has a bug ID
    assert "Root cause:" in chunk     # has a root cause
    assert "Fix:" in chunk            # has a fix

print("All chunk checks passed")