from database.dao import DAO
import networkx as nx

from model.collegamento import Collegamento


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self._nodes = DAO.get_filiali()
        self._edges = DAO.read_all_collegamenti()

        if self._nodes is None or self._edges is None:
            raise RuntimeError("Impossibile leggere i dati del database")

        self.G = nx.Graph()

        self.G.add_nodes_from(self._nodes)

        id_map = {}
        for filiale in self._nodes:
            id_map[filiale.id] = filiale

        for collegamento in self._edges:
            if collegamento.importo_medio >= threshold:
                filiale1 = id_map[collegamento.id1]
                filiale2 = id_map[collegamento.id2]
                self.G.add_edge(filiale1, filiale2, weight = collegamento.importo_medio)





    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
