from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.filiale import Filiale
from model.collegamento import Collegamento


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_banche() -> list[Banca] | None:
        """
        Restituisce tutti le banche
        :return: lista di tutte le banche
        """
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM banca"""
        try:
            cursor.execute(query)
            for row in cursor:
                banca = Banca(
                    id=row["id"],
                    codice = row["codice"],
                    nome=row["nome"])
                result.append(banca)
        except Exception as e:
            print(f"Errore durante la query get_banche: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_filiale() -> list[Filiale] | None:
        """
        Restituisce tutti le banche
        :return: lista di tutte le banche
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
                    citta = row["citta"],
                    provincia = row["provincia"],
                    latitudine = row["latitudine"],
                    longitudine = row["longitudine"])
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
        :return: lista di tutte le banche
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

    def read_collegamenti(self):
        #Un collegamento è: id_filiale_origine, id_filiale_destinazione e valore medio tra tutti i valori
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                cursor.execute("""SELECT id_filiale_origine, id_filiale_destinazione, AVG(importo), COUNT(*)
                                  FROM bonifico
                                  GROUP BY id_filiale_origine, id_filiale_destinazione  
                                        """)
                result = []
                for row in cursor:
                    collegamento = Collegamento(**row)
                    result.append(collegamento)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    def read_collegamenti_orientati(self, u):
        #Un collegamento è: id_filiale_origine, id_filiale_destinazione e valore medio tra tutti i valori
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """
                            SELECT id_filiale_destinazione, importo
                            FROM bonifico 
                            WHERE id_filiale_origine = %
                                                """
                cursor.execute(query, (u,))
                result = []
                for row in cursor:
                    result.append(row)  # ho filiali e importi dei bonifici inviati dalla filiale di origine
                return result
            finally:
                cursor.close()
        finally:
            conn.close()