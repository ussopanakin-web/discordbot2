import discord
from discord.ext import commands
from discord import app_commands
import random

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Lista de palabras aleatorias (15 palabras)
PALABRAS_ALEATORIAS = [
    "La goat utoniel",
    "En neon waves hay prostitutas",
    "Laura Farmer",
    "Azhesino gay",
    "Dice un tal faze que fixgamer mata juegos",
    "Papi P",
    "Nigga boy",
    "Sigma",
    "Tilin",
    "Insano",
    "Skibidi Toilet",
    "Tung Tung Sahur",
    "No eres sigma",
    "La PD son los amigos que hicimos en el camino"
]

# IDs de roles
ROL_PD_1 = 1445639612885110804
ROL_PD_2 = 1445639262446817380
ROL_WHITELIST = 1445637435638681691

@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Tokyo Ghoul"))
    try:
        synced = await bot.tree.sync()
        print(f"Se sincronizaron {len(synced)} comando(s)")
    except Exception as e:
        print(f"Error al sincronizar comandos: {e}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Responder a mentions o cuando el bot es mencionado
    if bot.user.mentioned_in(message):
        palabra_random = random.choice(PALABRAS_ALEATORIAS)
        await message.reply(f"**{palabra_random}**")
    
    await bot.process_commands(message)

@bot.tree.command(name="pd", description="Crear evento PD")
@app_commands.describe(
    hora="Hora del evento (obligatorio)",
    clima="Clima del evento (obligatorio)",
    dia="Día Lore (obligatorio)"
)
async def pd(interaction: discord.Interaction, hora: str, clima: str, dia: str):
    # Verificar permisos
    tiene_rol_1 = interaction.user.get_role(ROL_PD_1) is not None
    tiene_rol_2 = interaction.user.get_role(ROL_PD_2) is not None
    
    if not (tiene_rol_1 or tiene_rol_2):
        await interaction.response.send_message("❌ No tienes permiso para usar este comando.", ephemeral=True)
        return

    # Crear mensaje
    mensaje = f"""|| @everyone ||
#  **Evento PD**

  Dia Lore: {dia}

  Clima: {clima}

  Hora: {hora}"""

    # Enviar mensaje
    await interaction.channel.send(mensaje)
    await interaction.response.send_message("✅ Evento PD publicado correctamente.", ephemeral=True)

@bot.tree.command(name="whitelistlt", description="Dar rango Lore Team a un usuario")
@app_commands.describe(usuario="Usuario a whitelist")
async def whitelistlt(interaction: discord.Interaction, usuario: discord.User):
    # Verificar permisos
    if interaction.user.get_role(ROL_WHITELIST) is None:
        await interaction.response.send_message("❌ No tienes permiso para usar este comando.", ephemeral=True)
        return

    try:
        miembro = await interaction.guild.fetch_member(usuario.id)
        rol_lore_team = discord.utils.get(interaction.guild.roles, name="Lore Team")
        
        if not rol_lore_team:
            await interaction.response.send_message("❌ El rol 'Lore Team' no existe en el servidor.", ephemeral=True)
            return

        await miembro.add_roles(rol_lore_team)
        await interaction.response.send_message(f"✅ Se ha dado el rol Lore Team a {usuario.mention}", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"❌ Error al asignar el rol: {str(e)}", ephemeral=True)
        print(f"Error: {e}")

@bot.tree.command(name="removelt", description="Remover rango Lore Team de un usuario")
@app_commands.describe(usuario="Usuario a remover")
async def removelt(interaction: discord.Interaction, usuario: discord.User):
    # Verificar permisos
    if interaction.user.get_role(ROL_WHITELIST) is None:
        await interaction.response.send_message("❌ No tienes permiso para usar este comando.", ephemeral=True)
        return

    try:
        miembro = await interaction.guild.fetch_member(usuario.id)
        rol_lore_team = discord.utils.get(interaction.guild.roles, name="Lore Team")
        
        if not rol_lore_team:
            await interaction.response.send_message("❌ El rol 'Lore Team' no existe en el servidor.", ephemeral=True)
            return

        await miembro.remove_roles(rol_lore_team)
        await interaction.response.send_message(f"✅ Se ha removido el rol Lore Team a {usuario.mention}", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"❌ Error al remover el rol: {str(e)}", ephemeral=True)
        print(f"Error: {e}")

# Iniciar bot
TOKEN = "DISCORD_TOKEN"  # Reemplaza con tu token
bot.run(TOKEN)