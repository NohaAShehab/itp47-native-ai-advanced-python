from dataclasses import dataclass, field
#
# @dataclass
# class ChunkConfig:
#     size: int
#     overlap: int = 0
#     step: int = field(init=False)
#
#     def __post_init__(self) -> None:
#         if self.size <= 0:
#             raise ValueError(f"size must be > 0, got {self.size}")
#         if not 0 <= self.overlap < self.size:
#             raise ValueError(f"overlap must be in [0, {self.size})")
#         self.step = self.size - self.overlap
#
# c= ChunkConfig(200, 50)
# print(c)
# print(c.step)
# # c.step = 10000
# c2 = ChunkConfig(100, 100)



@dataclass(frozen=True)
class ChunkConfig:
    size: int
    overlap: int = 0
    step: int = field(init=False)

    def __post_init__(self) -> None:
        if self.size <= 0:
            raise ValueError(f"size must be > 0, got {self.size}")
        if not 0 <= self.overlap < self.size:
            raise ValueError(f"overlap must be in [0, {self.size})")
        self.step = self.size - self.overlap

c= ChunkConfig(200, 50)
print(c)
print(c.step)
# c.step = 10000
# c2 = ChunkConfig(100, 100)