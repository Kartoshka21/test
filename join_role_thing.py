import discord
from discord.ext import commands

TOKEN = "MTUxNzYyNjY5NTA2NTAxNDQwMw.GXf2_1.oX-hYmHxWg_qlNSQSidXJC9FHDFCjblgiMOrSo"

ROLE_ID = 1517625590415491133

intents = discord.Intents.default()
intents.members = True  

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"bot name {bot.user}")

@bot.event
async def on_member_join(member):
    role = member.guild.get_role(ROLE_ID)

    if role:
        try:
            await member.add_roles(role, reason="role gives")
            print(f"role name: {role.name} username: {member}")
        except Exception as e:
            print(f"error:{e}")

bot.run(TOKEN)