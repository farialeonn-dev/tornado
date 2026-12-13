import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

CARGO_PERMITIDO_NOME = "👑│Owner"

GIFS = {
    "traiva": ["https://media1.tenor.com/m/lfLsL3bhqocAAAAC/hmph.gif"],
    "tcute": ["https://media1.tenor.com/m/3blbzjCgNyOAAAAC/tatsumaki-smile.gif"],
    "morra": ["https://media1.tenor.com/m/2UwRnTV-dwUAAAAC/one-punch-man-opm.gif"]
}

def so_cargo_permitido():
    async def predicate(ctx):
        cargo = discord.utils.get(ctx.author.roles, name=CARGO_PERMITIDO_NOME)
        if cargo is None:
            await ctx.send(f"{ctx.author.mention} voce nao tem permissao", delete_after=5)
            return False
        return True
    return commands.check(predicate)

@bot.event
async def on_ready():
    print(f"Online como {bot.user}")
    for guild in bot.guilds:
        await guild.me.edit(nick="tornado furioso")

@bot.command(name="traiva")
@so_cargo_permitido()
async def traiva(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    gif = random.choice(GIFS["traiva"])
    embed = discord.Embed(description=f"ᥣᥱ᥆ᥒ fιᥴ᥆ᥙ ᥴ᥆꧑ rᥲι᥎ᥲ dᥱ {alvo.mention}", color=discord.Color.red())
    embed.set_image(url=gif)
    await ctx.send(embed=embed)

@bot.command(name="tcute")
@so_cargo_permitido()
async def tcute(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    gif = random.choice(GIFS["tcute"])
    embed = discord.Embed(description=f"ᥣᥱ᥆ᥒ fᥱz ᥴᥲrιᥒh᥆ ᥱ꧑ {alvo.mention}", color=discord.Color.pink())
    embed.set_image(url=gif)
    await ctx.send(embed=embed)

@bot.command(name="morra")
@so_cargo_permitido()
async def morra(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    gif = random.choice(GIFS["morra"])
    embed = discord.Embed(description=f"ᥣᥱ᥆ᥒ ᥲrrᥱgᥲç᥆ᥙ {alvo.mention}", color=discord.Color.dark_grey())
    embed.set_image(url=gif)
    await ctx.send(embed=embed)

bot.run("MTU4MTU0NzUzOTgzNDg2Nzc5NA.Giwuny.iNMkDiCWlv7oF-EeeacKme52Vrms6oDgKg0c8g")
