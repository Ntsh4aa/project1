import discord
from discord.ext import commands
import random
import requests
import os
description = '''An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here.'''

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
# command prefix 
bot = commands.Bot(command_prefix='!', description=description, intents=intents)


@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})') # type: ignore
    print('------')

@bot.command()

async def meme(ctx):
    # try by your self 2 min
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
 
    await ctx.send(file=picture)

bot.run(".GUGtD2.")

  

def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    res = requests.get(url)
    data = res.json()
    return f"{data['setup']} — {data['punchline']}"

@bot.command(name="joke")
async def joke(ctx):
    joke_text = get_joke()
    await ctx.send(joke_text)
