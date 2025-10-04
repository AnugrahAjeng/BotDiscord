class Command():

    def tambah(self, deskripsi):
        return "INSERT INTO tasks (description) VALUES (" + deskripsi + ")"

    def hapus(self, idtask):
        return "DELETE FROM task WHERE id = " + idtask

    def show(self):
        return "SELECT id, decription, completed FROM tasks"

    def lengkap(self, idtask):
        return "UPDATE tasks SET completed = 1 WHERE id = " + idtask