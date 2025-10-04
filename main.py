import discord
from client import Client

token = ""


intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)
client.run(token)