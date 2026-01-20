import pymysql
import os
from dotenv import load_dotenv

# Carica le variabili dal file .env
load_dotenv()

class DatabaseManager:
    def __init__(self):
        # Connessione gestita tramite pymysql 
        self.connection = pymysql.connect(
            host=os.getenv('DB_HOST'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME'),
            port=int(os.getenv('DB_PORT')),
            cursorclass=pymysql.cursors.DictCursor # Restituisce i dati come dizionari
        )

    def get_all_tasks(self):
        """Visualizza l'elenco dei task [cite: 5]"""
        with self.connection.cursor() as cursor:
            cursor.execute("SELECT * FROM tasks")
            return cursor.fetchall()

    def add_task(self, title):
        """Inserisce nuovi task [cite: 5]"""
        with self.connection.cursor() as cursor:
            # Lo stato iniziale è false (non completato) [cite: 4]
            sql = "INSERT INTO tasks (title, completed) VALUES (%s, %s)"
            cursor.execute(sql, (title, False))
            self.connection.commit()

    def delete_task(self, task_id):
        """Elimina task esistenti [cite: 5]"""
        with self.connection.cursor() as cursor:
            sql = "DELETE FROM tasks WHERE id = %s"
            cursor.execute(sql, (task_id,))
            self.connection.commit()