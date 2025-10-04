import discord
from test_add_task import AddTask
from test_delete_task import DeleteTask
from test_show_task import ShowTask
from test_complete_task import CompleteTask



class Client(discord.Client):

    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == self.user:
            return

        content = message.content.strip()
        content = content.lower()
        user_id = str(message.author.id)

        if content.startswith("!add "):
            desc = content[5:].strip()
            AddTask.jalanan(desc)

        elif content.startswith("!list"):
            ShowTask.jalankan()

        elif content.startswith("!done "):
            id = content[6:].strip()
            CompleteTask.jalankan(id)

        elif content.startswith("!delete "):
            id = content[8:].strip()
            DeleteTask.jalankan(id)
            print("Halooo")