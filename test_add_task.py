from database import Database
from command import Command

class AddTask():

    def jalankan(self, deskripsi):
        perintah = Command.tambah(deskripsi)

        conn = Database.getConn()
        conn.execute(perintah)
        conn.commit()

        print("Data berhasil ditambahkan")