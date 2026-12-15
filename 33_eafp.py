cfg = {"lr": "0.001", "epochs": "three"}

# LBYL: look before you leap
if "lr" in cfg and cfg["lr"].replace(".", "", 1).isdigit():
    lr = float(cfg["lr"])

# EAFP: easier to ask forgiveness than permission
try:
    epochs = int(cfg["epochs"])
except (KeyError, ValueError) as e:
    print("using default epochs:", type(e).__name__)
    epochs = 10
print(lr, epochs)
