def save() -> str:
    try:
        raise OSError("disk full")
    finally:
        return "saved"          # swallows the OSError!

print(save())
