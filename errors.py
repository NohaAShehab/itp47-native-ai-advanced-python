class DocpipeError(Exception):
    """Base class: catch this to handle any docpipe failure."""

class LoadError(DocpipeError):
    def __init__(self, path: str, line: int, reason: str) -> None:
        super().__init__(f"{path}:{line}: {reason}")
        self.path, self.line, self.reason = path, line, reason

class ConfigError(DocpipeError):
    pass
