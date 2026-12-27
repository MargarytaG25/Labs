import math


class StationStats:
    __slots__ = ("_min", "_max", "_sum", "_count")

    def __init__(self) -> None:
        self._min: float = math.inf
        self._max: float = -math.inf
        self._sum: float = 0.0
        self._count: int = 0

    def update(self, value: float) -> None:
        if value < self._min:
            self._min = value
        if value > self._max:
            self._max = value
        self._sum += value
        self._count += 1

    def merge(self, other: "StationStats") -> None:
        if other._count == 0:
            return
        if other._min < self._min:
            self._min = other._min
        if other._max > self._max:
            self._max = other._max
        self._sum += other._sum
        self._count += other._count

    @property
    def min(self) -> float:
        return self._min

    @property
    def max(self) -> float:
        return self._max

    @property
    def count(self) -> int:
        return self._count

    @property
    def mean(self) -> float:
        if self._count == 0:
            return 0.0
        raw_mean = self._sum / self._count
        return ((raw_mean * 10.0 + 0.5) // 1) / 10.0

    def __repr__(self) -> str:
        return f"{self.min:.1f};{self.mean:.1f};{self.max:.1f}"
