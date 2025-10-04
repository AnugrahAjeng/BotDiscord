from database import Database
from command import Command

class DeleteTask():

    def jalankan(self, id):
        perintah = Command.hapus(id)

        conn = Database.getConn()
        conn.execute(perintah)
        conn.commit()

        print("Data berhasil dihapus")