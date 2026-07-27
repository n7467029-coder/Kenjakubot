import discord
from discord.ext import commands
import google.genai as genai

# --- CONFIGURACIÓN DE CLAVES ---
DISCORD_TOKEN = "MTUzMTM2MjExMTQwODgzMjU4Mg.GcpjE0.7qBWdCd6N3vlHAUVzOdzTqD017MdH7_K5nSlOI"
GEMINI_API_KEY = "AQ.Ab8RN6JhoQflmr4-DuvLXiNyR1UBO4OFg1jzdY_2IyK9_-Oa-w"

# Configurar cliente de Gemini AI
ai_client = genai.Client(api_key=GEMINI_API_KEY)

# --- ESTILO Y PERSONALIDAD DE LA IA ---
SYSTEM_PROMPT = """
Actúa como un asistente refinado, frío, sumamente culto, intelectual y calculador.
Tu trabajo es responder a las preguntas de los usuarios en un servidor de eventos.
Te diriges a las personas de manera formal y educada pero distante, usando términos como 'participante' o 'estimado jugador'.
Tus respuestas deben ser concisas, elegantes, ingeniosas y entretenidas para mantener una conversación fluida.
"""

# Configuración de Intents y Prefijo "$"
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="$", intents=intents, help_command=None
)  # Desactivamos el help por defecto

# Base de datos en memoria
user_points = {}
proxima_colonia_info = "Pendiente de anunciar"


@bot.event
async def on_ready():
    print(f"♱ Kenjaku activado correctamente como {bot.user}")


# --- COMANDO DE AYUDA COMPLETO ---


@bot.command(name="comandos")
async def ver_comandos(ctx):
    """Muestra la lista completa de comandos disponibles."""
    mensaje_ayuda = (
        "♱ **[SISTEMA DE COMANDOS DE KENJAKU]**\n\n"
        "📜 **Comandos de Jugador:**\n"
        "▫ `$reglas` — Reglas oficiales de las colonias y Culling Games.\n"
        "▫ `$votos` — Tienda y lista de Votos Vinculantes canjeables.\n"
        "▫ `$colonia` — Consulta la fecha y datos de la próxima colonia.\n"
        "▫ `$puntos [@usuario]` — Muestra los Puntos Jujutsu acumulados.\n"
        "▫ `$top` — Tabla de clasificación con más puntos en el servidor.\n"
        "▫ `$kogane <pregunta>` — Habla directamente con la IA de Kenjaku.\n\n"
        "⚙️ **Comandos de Administrador:**\n"
        "▫ `$dar_puntos @usuario <cantidad>` — Otorga o quita Puntos Jujutsu.\n"
        "▫ `$set_colonia <texto>` — Modifica la información de la colonia."
    )
    await ctx.send(mensaje_ayuda)


# Alias por si escriben $help
@bot.command(name="help")
async def help_alias(ctx):
    await ver_comandos(ctx)


# --- COMANDOS PRINCIPALES DE INFORMACIÓN ---


@bot.command(name="reglas")
async def ver_reglas(ctx):
    """Muestra las reglas principales de las colonias."""
    mensaje = (
        "🌀 𐚁 ֹ ִ **Reglas Generales — Culling Games** ִ ֹ ୧\n\n"
        "1️⃣ **Puntuación por Posición:**\n"
        "└ 1°: 75 pts | 2°: 55 pts | 3°: 45 pts | 4°: 30 pts | 5°: 20 pts (Top 3 clasifica a la final).\n\n"
        "2️⃣ **Muerte y Reaparición:**\n"
        "└ Eliminación directa al morir, salvo uso de <@&1525012723879116902> o <@&1523466588798582804>.\n\n"
        "3️⃣ **Creación de Reglas en Juego:**\n"
        "└ Cuesta **15 Puntos en Colonia**. Cada baja de jugador/maldición otorga 5 pts.\n\n"
        "4️⃣ **Límite de Tiempo (10 Min):**\n"
        "└ Debes puntuar antes de 10 min o sufrirás la eliminación de técnica maldita.\n\n"
        "5️⃣ **Fair Play:**\n"
        "└ Conductas tétricas, antijuego o tóxicas resultarán en expulsión de los juegos.\n\n"
        "📌 *Detalles técnicos y comandos de Kogane en <#1522735555950149774>.*"
    )
    await ctx.send(mensaje)


@bot.command(name="votos")
async def ver_votos(ctx):
    """Muestra la tienda de Votos Vinculantes canjeables."""
    mensaje = (
        "🏯 拘束力の · **Votos Vinculantes** · ⛩️\n"
        "*Intercambia tus puntos jujutsu por favores estratégicos en el campo de batalla.*\n\n"
        "📜 **Votos Canjeables (交換可能な議決権):**\n\n"
        "🏮 **01. Decreto Supremo** *(45 pts)*:\n"
        "└ Permite añadir una nueva regla canjeable a la lista de los Culling Games.\n\n"
        "🏮 **02. Petición de Favor** *(80 pts)*:\n"
        "└ Permite crear un nuevo voto vinculante (accesible para todos tras la compra).\n\n"
        "🏮 **03. Abolición de Ley** *(80 pts)*:\n"
        "└ Permite quitar una regla existente de la lista de reglas canjeables.\n\n"
        "🏮 **04. Reencarnación** *(70 pts)*:\n"
        "└ Otorga el rol <@&1523466588798582804>. Permite jugar la siguiente colonia si mueres.\n\n"
        "🏮 **05. Vida Extra** *(65 pts)*:\n"
        "└ Otorga el rol <@&1525012723879116902>. Permite reaparecer en la colonia actual.\n\n"
        "🏮 **06. Acceso al Taller** *(500 pts)*:\n"
        "└ Permite el uso del Workshop para alterar el destino de la partida.\n\n"
        "🏮 **07. Pintura de la Muerte** *(65 pts)*:\n"
        "└ Te permite solicitar un rol personalizado a tu gusto.\n\n"
        "♱ *Gasta tus puntos con sabiduría; cada elección cambiará el rumbo de tu batalla.* ♱"
    )
    await ctx.send(mensaje)


@bot.command(name="colonia")
async def proxima_colonia(ctx):
    """Muestra la fecha y datos de la próxima colonia."""
    mensaje = (
        "🏯 拘束力の · **Estado de la Colonia** · ⛩️\n"
        "*Información oficial sobre el próximo escenario de los Culling Games.*\n\n"
        "📜 **Próxima Sesión Programada:**\n"
        f"└ Ubicación / Horario: `{proxima_colonia_info}`\n\n"
        "♱ *Prepárate para el despliegue; la supervivencia depende de tu estrategia.* ♱"
    )
    await ctx.send(mensaje)


@bot.command(name="puntos")
async def ver_puntos(ctx, usuario: discord.Member = None):
    """Muestra los Puntos Jujutsu (JJTS) acumulados."""
    usuario = usuario or ctx.author
    pts = user_points.get(usuario.id, 0)
    mensaje = (
        "🏯 拘束力の · **Registro de Puntos Jujutsu** · ⛩️\n"
        "*Consulta el balance de Puntos JJTS acumulados en el servidor.*\n\n"
        "📜 **Ficha del Participante:**\n"
        f"└ Jugador: {usuario.mention}\n"
        f"└ Puntos Jujutsu (JJTS): **{pts} pts**\n\n"
        "♱ *Usa tus puntos para adquirir Votos Vinculantes con `$votos`.* ♱"
    )
    await ctx.send(mensaje)


@bot.command(name="top")
async def top_puntos(ctx):
    """Muestra la tabla de clasificación con los jugadores con más puntos."""
    if not user_points:
        await ctx.send(
            "🏯 拘束力の · **Tabla de Clasificación** · ⛩️\n\n"
            "📜 **Registro Vacío:**\n"
            "└ Aún ningún participante ha registrado Puntos Jujutsu.\n\n"
            "♱ *Demuestra tu poder en la colonia para entrar al ranking.* ♱"
        )
        return

    # Muestra el indicador de "Escribiendo..." mientras busca los nombres de usuario
    async with ctx.typing():
        jugadores_ordenados = sorted(
            user_points.items(), key=lambda item: item[1], reverse=True
        )

        lista_top = ""
        medallas = ["🥇", "🥈", "🥉"]

        for i, (user_id, pts) in enumerate(jugadores_ordenados[:10]):
            icono = medallas[i] if i < 3 else "🏮"

            # Intenta obtener el usuario del servidor (cache o petición directa)
            usuario = ctx.guild.get_member(user_id)
            if not usuario:
                try:
                    usuario = await ctx.guild.fetch_member(user_id)
                except Exception:
                    usuario = None

            # Si encuentra al usuario muestra su mención/tag, si no, un nombre por defecto
            nombre = (
                usuario.mention
                if usuario
                else f"Jugador Desconocido (`{user_id}`)"
            )
            lista_top += (
                f"{icono} **#{i+1}** {nombre}\n└ Balance: **{pts} JJTS**\n\n"
            )

        mensaje = (
            "🏯 拘束力の · **Tabla de Clasificación** · ⛩️\n"
            "*Los mejores hechiceros y participantes de los Culling Games.*\n\n"
            f"📜 **Ranking Oficial (Top 10):**\n\n{lista_top}"
            "♱ *Alcanza la cima para asegurar tu lugar en la colonia final.* ♱"
        )

    await ctx.send(mensaje)

# --- CHATBOT ASISTENTE (GEMINI AI) ---

import aiohttp


@bot.command(name="kogane")
async def hablar_con_kogane(ctx, *, pregunta: str):
    async with ctx.typing():
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": f"{SYSTEM_PROMPT}\n\nEl participante pregunta: {pregunta}"
                        }
                    ]
                }
            ]
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload) as resp:
                    data = await resp.json()
                    texto = data["candidates"][0]["content"]["parts"][0][
                        "text"
                    ]
                    await ctx.send(f"🧠 **Kenjaku:** {texto}")
        except Exception as e:
            await ctx.send("⚠️ *Ocurrió un error al conectar con la IA.*")
            print(f"Error: {e}")
# --- COMANDOS DE ADMINISTRACIÓN ---


@bot.command(name="dar_puntos")
@commands.has_permissions(administrator=True)
async def dar_puntos(ctx, usuario: discord.Member, cantidad: int):
    """Añade o resta puntos a un usuario."""
    user_points[usuario.id] = user_points.get(usuario.id, 0) + cantidad
    await ctx.send(
        f"✅ Se le han concedido **{cantidad} pts JJTS** al participante {usuario.mention}. Total: **{user_points[usuario.id]} pts**."
    )


@bot.command(name="set_colonia")
@commands.has_permissions(administrator=True)
async def set_colonia(ctx, *, nueva_info: str):
    """Actualiza la información de la próxima colonia."""
    global proxima_colonia_info
    proxima_colonia_info = nueva_info
    await ctx.send(
        f"📌 Datos de colonia actualizados por el administrador a: `{proxima_colonia_info}`"
    )


# --- INICIAR EL BOT ---
bot.run(DISCORD_TOKEN)