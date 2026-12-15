from batches import Batches

batches = Batches(["a", "b", "c"], 2)
print(list(batches))
print(list(batches))         # same iterator: already used up

scores = map(float, ["0.9", "0.7", "0.8"])
print(max(scores))
print(max(scores, default="empty"))
