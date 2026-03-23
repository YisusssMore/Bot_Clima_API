import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import requests
import pyttsx3

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

engine = pyttsx3.init()

def get_Weather(city: str, idioma: str = 'es') -> str:
    try:
        base_url = f"https://wttr.in/{city}?format=%C+%t&lang={idioma}"
        response = requests.get(base_url)

        if response.status_code == 200:
            return response.text.strip()
        else:
            return "No se pudo obtener el clima."
    except:
        return "Error al conectar con la API."

def speak(text: str):
    engine.say(text)
    engine.runAndWait()

@bot.command()
async def start(ctx):
    await ctx.send("Bienvenido. Usa !clima <ciudad> para ver el clima.")

@bot.command()
async def clima(ctx, city: str , idioma: str = 'es') -> str:
    idiomas_validos = ["es", "en", "fr", "ru"]

    if idioma not in idiomas_validos:
        await ctx.send("Idioma no válido. Usa: es, en, fr, ru")
        
        return

    weather_info = get_Weather(city, idioma)

    await ctx.send(f"El clima en {city} es: {weather_info}")

bot.run(TOKEN)