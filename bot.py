
import discord
from discord.ext import commands
from config import token

intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix='/', intents=intents)


# Membuat class Car
class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"Warna mobil: {self.color}\nMerek mobil: {self.brand}"


@client.event
async def on_ready():
    print(f'NovaBot berhasil login sebagai {client.user}')


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith(client.command_prefix):
        await client.process_commands(message)
    else:
        await message.channel.send(message.content)


# Handler /about
@client.command()
async def about(ctx):
    await ctx.send('Saya adalah NovaBot! 🤖')


# Handler /info
@client.command()
async def info(ctx):
    await ctx.send('NovaBot adalah bot Discord serbaguna!')


# Handler baru /car
@client.command()
async def car(ctx, color, brand):
    mobil = Car(color, brand)
    await ctx.send(mobil.info())


# Menjalankan bot
client.run(token)
