from telegram.ext import Application, CommandHandler, MessageHandler, filters

# Функция для команды /start
async def start(update, context):
    await update.message.reply_text(
        "Привет! Отправь мне два числа через пробел:\n"
        "Сначала количество литров, потом количество километров.\n"
        "Пример: 50 600"
    )

# Функция обработки сообщений с числами
async def calculate(update, context):
    try:
        # Разбиваем текст на два числа
        parts = update.message.text.split()
        if len(parts) != 2:
            await update.message.reply_text("Нужно ввести два числа через пробел!")
            return

        liters = float(parts[0])
        km = float(parts[1])

        if km == 0:
            await update.message.reply_text("Километры не могут быть равны нулю!")
            return

        result = (liters / km) * 100
        await update.message.reply_text(f"Расход топлива: {result:.2f} л/100 км")

    except ValueError:
        await update.message.reply_text("Пожалуйста, введи числа правильно!")

def main():
    # Вставь сюда токен своего бота
    TOKEN = "7497680615:AAFsF8OZnn6-93VsQj37w8M3ILRHGwlFlGk"

    app = Application.builder().token(TOKEN).build()

    # Обработчики
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, calculate))

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
