def read_epochs(raw: str, source: str) -> int:
    try:
        return int(raw)
    except ValueError as e:
        e.add_note(f"while reading epochs from {source}")
        raise                              # re-raise the same exception

read_epochs("3.5", "config.yaml")
