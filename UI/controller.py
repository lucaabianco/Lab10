import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        soglia_importo = self._view.importo_medio_minimo.value
        if soglia_importo is None or soglia_importo.strip() == "":
            self._view.show_alert("Inserire un valore!")
            return

        try:
            soglia_importo = float(soglia_importo.replace(",", "."))
        except ValueError:
            self._view.show_alert("Inserire un valore valido!")
            return

        try:
            self._model.costruisci_grafo(soglia_importo)
        except Exception as e:
            self._view.show_alert(f"Si è verificato un errore: {e}")
            return

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))

        for filiale1, filiale2, dati in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{filiale1.nome} -> {filiale2.nome}: f{dati["weight"]:.2f} €"))

        self._view.update()


