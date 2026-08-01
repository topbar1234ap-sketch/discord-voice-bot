import discord
from discord.ext import commands

from config import TOKEN
from voice import VoiceManager
from views import ControlPanel

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

voice = VoiceManager(bot)


@bot.event
async def on_ready():

    print(f"Запущен как {bot.user}")

    # регистрация slash-команд
    await bot.load_extension("commands")

    try:
        synced = await bot.tree.sync()
        print(f"Синхронизировано {len(synced)} команд")
    except Exception as e:
        print(e)

    # регистрация постоянных кнопок
    # bot.add_view(ControlPanel())


@bot.event
async def on_voice_state_update(member, before, after):
    await voice.on_voice_update(member, before, after)


bot.run("MTUzMjkwNjQ5NzI4MDA0OTI2Mw.GhhZrL.J1LqTogiBDc0OX0x0dDrTU26PM8bRCiKdlWosc")