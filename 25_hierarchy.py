class DocpipeError(Exception):
    """Base class: catch this to handle any docpipe failure."""

class LoadError(DocpipeError):
    def __init__(self, path: str, line: int, reason: str) -> None:
        super().__init__(f"{path}:{line}: {reason}")
        self.path, self.line, self.reason = path, line, reason

class ConfigError(DocpipeError):
    pass

try:
    raise LoadError("docs.jsonl", 3, "invalid JSON")
except DocpipeError as e:                  # catches every docpipe error
    print(type(e).__name__, "|", e)
    if isinstance(e, LoadError):
        print("line", e.line)

print([c.__name__ for c in LoadError.__mro__])
