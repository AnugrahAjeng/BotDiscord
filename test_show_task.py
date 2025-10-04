from database import Database
from command import Command

class ShowTask():

    def jalankan(self):
        perintah = Command.show()

        conn = Database.getConn()

        cursor = conn.cursor()
        cursor.execute(perintah)
        rows = cursor.fetchhall()
        print("ID | Task")
        print("-----------------------")
        for row in rows:
            print(f"{row[0]}  | {row[1]}")