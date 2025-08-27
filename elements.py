# classe pacco 
class Package:
    def __init__(self, code: str, weight: float, fragility: int, priority: int):
       self._code = code
       self._weight = weight
       self._fragility = fragility
       self._priority = priority

    @property
    def code(self) -> str:
        return self._code

    @property
    def weight(self) -> float:
        return self._weight
    @property
    def fragility(self) -> int:
        return self._fragility
    @property
    def priority(self) -> int:
        return self._priority

    def __repr__(self) -> str:
        return f"{self._code} {self._weight} {self._fragility} {self._priority}"