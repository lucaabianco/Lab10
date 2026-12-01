from dataclasses import dataclass

@dataclass
class Collegamento:
    id1 : int
    id2 : int
    importo_medio : float
    peso : int

    def __str__(self):
        return f" Filiale origine: {self.id1} -> filiale destinazione{self.id2}: importo medio: {self.importo_medio}, numero di bonifici: {self.peso} "
    def __hash__(self) -> int:
        return hash(self.id1)