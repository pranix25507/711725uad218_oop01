from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text):
        return cls(*map(int, text.split(".")))

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


versions = [
    Version.parse("1.9.2"),
    Version.parse("1.9.10"),
    Version.parse("1.10.0"),
    Version.parse("2.0.0")
]

versions.sort()

print([str(v) for v in versions])
print(max(versions))
print(Version.parse("2.0.0") in versions)