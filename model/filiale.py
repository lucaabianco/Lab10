from dataclasses import dataclass

@dataclass
class Filiale:
    id: int
    codice: str
    nome: str
    citta: str


    def __eq__(self, other):
        return isinstance(other, Filiale) and self.id == other.id

    def __str__(self):
        return f"{self.nome} di {self.citta}"

    def __repr__(self):
        return f"{self.nome} di {self.citta}"

    def __hash__(self):
        return hash(self.id)
