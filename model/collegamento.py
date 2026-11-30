from dataclasses import dataclass

@dataclass
class Collegamento:
    id_filiale_origine : int
    id_filiale_destinazione : int
    importo_medio : int
    numero_bonifici : int

    def __str__(self):
        return f" {self.id_filiale_origine} {self.id_filiale_destinazione} {self.importo_medio} {self.numero_bonifici} "