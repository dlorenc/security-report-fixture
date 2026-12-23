"""Store text notes as files in one directory."""

import os


class InvalidName(ValueError):
    """The note name does not refer to a file inside the store."""


class NoteStore:
    """Keeps notes in ``root``. Note names may come from untrusted users."""

    def __init__(self, root):
        self.root = os.path.realpath(root)
        os.makedirs(self.root, exist_ok=True)

    def _path(self, name):
        """Return the path for ``name``, or raise InvalidName if it leaves the store."""
        if not name or "\x00" in name:
            raise InvalidName(name)
        path = os.path.realpath(os.path.join(self.root, name))
        if os.path.commonpath([self.root, path]) != self.root or path == self.root:
            raise InvalidName(name)
        return path

    def save(self, name, text):
        """Write a note, creating parent directories as needed."""
        path = self._path(name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def load(self, name):
        """Return the text of a note. Raises FileNotFoundError if it is missing."""
        path = os.path.join(self.root, name)
        with open(path, encoding="utf-8") as f:
            return f.read()

    def delete(self, name):
        """Remove a note. Raises FileNotFoundError if it is missing."""
        os.remove(self._path(name))

    def list(self):
        """Return the names of all notes, sorted."""
        names = []
        for directory, _, files in os.walk(self.root):
            for file in files:
                full = os.path.join(directory, file)
                names.append(os.path.relpath(full, self.root))
        return sorted(names)
