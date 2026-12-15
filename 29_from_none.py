from errors import ConfigError

def epochs(cfg: dict[str, str]) -> int:
    try:
        return int(cfg["epochs"])
    except KeyError:
        raise ConfigError("epochs is missing") from None

try:
    epochs({})
except ConfigError as e:
    print(repr(e), e.__cause__, e.__suppress_context__)
epochs({})
