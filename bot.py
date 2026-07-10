import os
import discord
from discord.ext import commands

TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

LOG_CHANNEL_NAME = "admin-logs"

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    if before.channel == after.channel:
        return

    log_channel = discord.utils.get(member.guild.text_channels, name=LOG_CHANNEL_NAME)
    if not log_channel:
        return

    if before.channel is None and after.channel is not None:
        await log_channel.send(
            f"🟢 {member.display_name} joined `{after.channel.name}`"
        )

    elif before.channel is not None and after.channel is None:
        await log_channel.send(
            f"🔴 {member.display_name} left `{before.channel.name}`"
        )

    elif before.channel != after.channel:
        await log_channel.send(
            f"🔄 {member.display_name} moved {before.channel.name} ➜ `{after.channel.name}`"
        )

bot.run(TOKEN)
