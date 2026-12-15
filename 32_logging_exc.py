import logging

logging.basicConfig(format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("docpipe")

def load(raw: str, n: int) -> int | None:
    try:
        return int(raw)
    except ValueError:
        log.exception("record %d skipped", n)    # message + traceback
        return None

print(load("12", 1), load("twelve", 2))
