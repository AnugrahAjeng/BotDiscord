from database import Database
from command import Command

class CompleteTask():

    def jalankan(self, idtask):
        perintah = Command.lengkapi(idtask)

        conn = Database.getConn()
        conn.execute(perintah)
        conn.commit()

        print("Tugas complete")