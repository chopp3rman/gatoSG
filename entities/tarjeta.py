from persistance.db import get_connection
from security.crypto import encrypt, decrypt

class Tarjeta:
    def __init__(self, idUsuarios:int, banco:str, number:str):
        """
        inicializa un objeto user
        """
        self.idUsuarios = idUsuarios
        self.banco = banco
        self.number = number

    def incert(idUsuarios, banco, number):
        connection = get_connection()
        cursor = connection.cursor()

        number_encrypt = encrypt(number)
        sql = "INSERT INTO tarjeta (idUsuario, banco, number) VALUES (%s, %s, %s)"
        cursor.execute(sql, (idUsuarios, banco, number_encrypt))
        connection.commit()
        
        cursor.close()
        connection.close()

    def check_account_exists(number):
        
        connection = get_connection()
        cursor = connection.cursor()

        sql = "SELECT number FROM tarjeta WHERE number = %s"
        cursor.execute(sql, (number,))

        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return len(rows) > 0
    
    def get_tarjeta():
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT idUsuarios, banco, number FROM tarjeta"

        cursor.execute(sql)
        rows = cursor.fetchall()

        return[
            Tarjeta(idUsuarios = row["idUsuarios"],
                 banco = row["banco"],
                 number = decrypt(row["number"])
                 )
            for row in rows
        ]

    def get_tarjerta_by_number(number):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT idUsuarios, banco, number FROM tarjeta WHERE number = %s"

        cursor.execute(sql, (number,))
        row = cursor.fetchone()

        if row is None:
            return None
        else:
            return Tarjeta(
                idUsuarios = row["idUsuarios"],
                banco = row["banco"],
                number = row["number"]
            )

        