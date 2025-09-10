from flask import Flask, render_template, request, make_response, redirect, url_for
from threading import Thread
import re
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import nest_asyncio
from telegram.ext import CommandHandler
nest_asyncio.apply()
from notas import notas_terraplanistas

# === FLASK APP ===
app = Flask(__name__)
PASSWORD = "textoplano"
FLAG = "la-bandera-es{iluminado}"
BOT_TOKEN = "7773740097:AAEkbXxAIGiXL10pZB9LGcypvs8AeRJqGO8"
RUTA_IMAGEN = r"C:\Users\liber\Downloads\terraplanismo.png"

RESPUESTAS_BOT = {
    "hellfire": "1D",
    "maquiavelo": "2E",
    "iluminado": "3S",
    "esotérica": "4I",
    "alien": "5N",
    "bienvenido": "6F",
    "sqli_exitoso": "7O",
    "conquistar_el_plano": "8R",
    "prim": "9M",
    "aleph": "10A",
    "rednex": "11N",
}

# Credenciales válidas del panel de acceso
USERS = {
    "Sofia.is.Punk": {
        "password": "t1eRr4/Pl4nA",
        "flag": "la-bandera-es{hellfire}",
    },
    "Flatfunkel": {
        "password": "V3rd4d/0cult4",
        "flag": "la-bandera-es{rednex}",
    },
}

# /start → mensaje + imagen
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje = (
        "🌐 *Bienvenido al nodo de acceso restringido del Terraplanismo Supervivencialista\\.*\n\n"
        "🧠 Creemos en la verdad más allá de los domos, las vacunas y las instituciones\\.\n"
        "⚠️ Este canal es solo para operativos iniciados\\.\n"
        "Si estás acá, es porque fuiste seleccionao\\.\n\n"
        "🔐 Ingresá la *contraseña* para acceder\\.\n"
        "_\\(La verdad está más allá de lo visible a los ojos\\.\\.\\.\\)_"
    )

    try:
        with open(RUTA_IMAGEN, "rb") as imagen:
            await update.message.reply_document(
                document=imagen,
                caption=mensaje,
                parse_mode="MarkdownV2"
            )
    except FileNotFoundError:
        await update.message.reply_text("⚠️ No se encontró la imagen. Contactá al administrador, ñery.")

# Lógica del bot
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje = update.message.text.strip().lower()

    if mensaje in RESPUESTAS_BOT:
        await update.message.reply_text(RESPUESTAS_BOT[mensaje])
    elif mensaje == PASSWORD:
        await update.message.reply_text(f"✅ Contraseña correcta.\n{FLAG}")
    else:
        await update.message.reply_text("❌ Esa no es la palabra. Solo los despiertos la conocen.")

async def correr_bot():
    bot = ApplicationBuilder().token(BOT_TOKEN).build()
    bot.add_handler(CommandHandler("start", start))  
    bot.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("📡 Bot activo. Esperando mensajes...")
    await bot.run_polling()

from notas import notas_terraplanistas

@app.route('/')
def index():
    iluminado = request.cookies.get('iluminado')

    if iluminado is None:
        resp = make_response("<h2>Acceso no autorizado</h2><p>No estás iluminado aún.</p><p>Ingresar es como quitarle una galletita a un bebé terraglobo.</p><p><a href='/login'>Iniciar sesión</a></p>")
        resp.set_cookie('iluminado', 'False')
        return resp

    if iluminado != 'True':
        return "<h2>Acceso no autorizado</h2><p>No estás iluminado aún.</p><p>Ingresar es como quitarle una galletita a un bebé terraglobo.</p><p><a href='/login'>Iniciar sesión</a></p>"

    return render_template('index.html', notas=notas_terraplanistas)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario', '')
        contrasena = request.form.get('contrasena', '')

        datos = USERS.get(usuario)
        if datos and contrasena == datos["password"]:
            resp = make_response(render_template('login.html', alert=datos["flag"]))
            resp.set_cookie('iluminado', 'True')
            return resp

        return render_template('login.html', error='Usuario o contraseña incorrectos')

    return render_template('login.html')


@app.route('/submit', methods=['POST'])
def submit():
    flag = request.form.get('flag')
    if flag == 'CTF{vamo_arriba_flask}':
        return "✅ ¡Correcto, ñery!"
    return "❌ Esa no es la flag, no seas gil."

@app.route('/nota/<slug>')
def ver_nota(slug):
    nota = notas_terraplanistas.get(slug)
    if nota is None:
        return "<h2>Nota no encontrada, ñery.</h2>", 404
    return render_template('nota.html', **nota)


@app.route('/cpanel', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        usuario = request.form.get('usuario', '')

        patrones_sqli = [
            r"(?i)^' or 1=1 --$",
            r"(?i)^' or '1'='1' --$",
            r'(?i)^" or "1"="1" --$',
            r"(?i)^admin' --$",
            r"(?i)^admin\" --$",
            r"(?i)^' or 1=1#$",
            r"(?i)^' or '1'='1'#$",
            r'(?i)^" or "1"="1"#$',
            r"(?i)^' or 1=1;$",
            r"(?i)^' or true --$",
            r"(?i)^' or true;$",
            r"(?i)^' or 'a'='a' --$",
            r"(?i)^1=1 --$",
            r"(?i)^1=1#$",
            r"(?i)^' or 1=1--$",
            r"(?i)^' or 1=1#$",
            r"(?i)^' or 1=1;$",
            r"(?i)^or 1=1 --$",
            r"(?i)^or 1=1--$",
            r"(?i)^or 1=1;$",
            r"(?i)^or true --$",
            r"(?i)^or true;$",
            r"(?i)^or '1'='1' --$",
            r"(?i)^or '1'='1'#$",
        ]

        for patron in patrones_sqli:
            if re.match(patron.strip(), usuario.strip()):
                return "<h2>Bienvenido admin</h2><p>la-bandera-es{sqli_exitoso}</p>"

        return "<p>Usuario o contraseña incorrectos.</p>" + render_template('cpanel.html')

    return render_template('cpanel.html')

app_secreta = Flask('app_secreta')

@app_secreta.route('/')
def secreto():
    return "<h1>🌍 Bienvenido al núcleo del Terraplanismo Esotérico™</h1><p>la-bandera-es{esotérica}</p>"

def correr_flask_secreta():
    app_secreta.run(host='0.0.0.0', port=7777, debug=False)


def correr_flask():
    app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == '__main__':
    Thread(target=correr_flask).start()           # Puerto 5000
    Thread(target=correr_flask_secreta).start()   # Puerto 7777
    asyncio.run(correr_bot())
