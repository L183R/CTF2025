# bot_terraplanismo.py
import os
from pathlib import Path
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

# === CONFIGURACIÓN BÁSICA ===
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
IMAGE_FILENAME = "terraplanismo.png"  # debe estar en el mismo directorio del script

PASSWORD = "textoplano"
FLAG = "la-bandera-es{iluminado}"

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

# === HANDLERS ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    mensaje = (
        "🌐 Bienvenido al nodo de acceso restringido del Terraplanismo Supervivencialista.\n\n"
        "🧠 Creemos en la verdad más allá de los domos, las vacunas y las instituciones.\n"
        "⚠️ Este canal es solo para operativos iniciados.\n"
        "Si estás acá, es porque fuiste seleccionao.\n\n"
        "🔐 Ingresá la contraseña para acceder.\n"
        "(La verdad está más allá de lo visible a los ojos...)"
    )

    ruta_imagen = Path(__file__).parent / IMAGE_FILENAME
    if ruta_imagen.is_file():
        with ruta_imagen.open("rb") as img:
            await update.message.reply_photo(photo=img, caption=mensaje)
    else:
        await update.message.reply_text(
            f"⚠️ No se encontró la imagen '{IMAGE_FILENAME}' al lado del script, ñery."
        )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    mensaje = update.message.text.strip().lower()

    if mensaje in RESPUESTAS_BOT:
        await update.message.reply_text(RESPUESTAS_BOT[mensaje])
    elif mensaje == PASSWORD:
        await update.message.reply_text(f"✅ Contraseña correcta.\n{FLAG}")
    else:
        await update.message.reply_text("❌ Esa no es la palabra. Solo los despiertos la conocen.")

# === MAIN ===
def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Falta configurar la variable de entorno TELEGRAM_BOT_TOKEN")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("📡 Bot activo. Esperando mensajes...")
    app.run_polling()

if __name__ == "__main__":
    main()
