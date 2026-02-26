from telegram import (
    Update,
    InlineQueryResultArticle,
    InputTextMessageContent,
)
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    filters,
    InlineQueryHandler,
)
import configparser


def initiate_bot() -> None:
    TOKEN = get_api_token()
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(
        MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    )
    application.add_handler(CommandHandler('caps', caps))
    application.add_handler(InlineQueryHandler(inline_caps))
    application.add_handler(MessageHandler(filters.COMMAND, unknown))
    application.run_polling()


async def start(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    text = (
        "I'm lghou's bot, please talk to me! "
        "I will repeat what you say"
    )
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text=text
    )


async def echo(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=update.message.text,
    )


async def caps(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    text_caps = ' '.join(context.args).upper()
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text=text_caps
    )


async def inline_caps(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    query = update.inline_query.query
    if not query:
        return
    results = list()
    results.append(
        InlineQueryResultArticle(
            id=query.upper(),
            title='Caps',
            input_message_content=InputTextMessageContent(
                query.upper()
            ),
        )
    )
    await context.bot.answer_inline_query(
        update.inline_query.id, results
    )


async def unknown(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Sorry, I didn't understand that command.",
    )


def get_api_token() -> str:
    import os
    token = os.environ.get('TELEGRAM_BOT_TOKEN')
    if token:
        return token
    config = configparser.ConfigParser()
    config.read('config.ini')
    return config['DEFAULT']['API_TOKEN']


if __name__ == '__main__':
    initiate_bot()
