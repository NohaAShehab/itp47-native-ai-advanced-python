def validate_all(records: list[dict[str, str]]) -> None:
    errors: list[Exception] = []
    for i, r in enumerate(records):
        if "text" not in r:
            errors.append(KeyError(f"record {i}: no text"))
        elif not r["text"].strip():
            errors.append(ValueError(f"record {i}: blank text"))
    if errors:
        # print(errors)
        raise ExceptionGroup("invalid records", errors)

try:
    validate_all([{"text": "ok"}, {}, {"text": " "}, {}])
# except* Exception as g :
#     print([e.args[0] for e in g.exceptions])
#
except* KeyError as g:
    print("missing:", [e.args[0] for e in g.exceptions])
except* ValueError as g:
    print("blank:  ", [e.args[0] for e in g.exceptions])
