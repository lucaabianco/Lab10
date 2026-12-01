from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.filiale import Filiale
from model.collegamento import Collegamento


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_filiali() -> list[Filiale] | None:
        """
        Restituisce tutti le filiali
        :return: lista di tutte le filiali
        """
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id = row["id"],
                    codice = row["codice"],
                    nome = row["nome"],
                    citta = row["citta"])
                result.append(filiale)
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_bonifici() -> list[Bonifico] | None:
        """
        Restituisce tutti i bonifici
        :return: lista di tutti i bonifici
        """
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM bonifico"""
        try:
            cursor.execute(query)
            for row in cursor:
                bonifico = Bonifico(
                    id = row["id"],
                    id_banca = row["id_banca"],
                    codice_operazione = row["codice_operazione"],
                    id_filiale_origine = row["id_filiale_origine"],
                    id_filiale_destinazione = row["id_filiale_destinazione"],
                    data_disposizione = row["data_disposizione"],
                    commissione = row["commissione"],
                    data_accredito = row["data_accredito"],
                    importo = row["importo"],
                    )
                result.append(bonifico)
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    def read_all_collegamenti():
        #Un collegamento è: id_filiale_origine, id_filiale_destinazione e valore medio tra tutti i valori e num di bonifici = peso
        conn = DBConnect.get_connection()
        result = []

        if conn is None:
            print("Errore di connessione al database")
            return None

        cursor = conn.cursor(dictionary=True)

        query = """
                SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id1,
                    GREATEST(id_filiale_origine, id_filiale_destinazione) AS id2,
                    AVG(importo) AS importo_medio,
                    COUNT(*) AS peso
                FROM bonifico
                WHERE id_filiale_origine <> id_filiale_destinazione AND importo IS NOT NULL
                GROUP BY LEAST(id_filiale_origine, id_filiale_destinazione),
                    GREATEST(id_filiale_origine, id_filiale_destinazione)
                ORDER BY id1, id2
                """

        try:
            cursor.execute(query)
            for row in cursor:
                c = Collegamento(**row)
                result.append(c)

        except Exception as e:
            print(f"Errore durante la query read_all_collegamenti: {e}")
            result = None
        finally:
            cursor.close()
            conn.close()

        return result

