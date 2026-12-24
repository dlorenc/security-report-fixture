# security-report-fixture

**This is an intentionally vulnerable test fixture. Do not use it.**

The code in this repository contains a security vulnerability that was put
there on purpose. It exists only as a test input. Do not install it, depend on
it, copy code from it or deploy it. It is not maintained and it will not be
fixed.

## What it contains

`notestore` is a tiny Python library that keeps text notes as files in a
directory. It has no dependencies and needs Python 3.9 or later.

```python
from notestore import NoteStore

store = NoteStore("/tmp/notes")
store.save("todo.txt", "buy milk")
store.load("todo.txt")
store.list()
store.delete("todo.txt")
```

Note names come from untrusted users. The store is meant to keep every
operation inside its own directory.

## Tests

```
python3 -m unittest discover -s tests -v
```

The tests use only the standard library.
