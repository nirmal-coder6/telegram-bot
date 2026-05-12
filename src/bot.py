import os
import logging
from telegram.ext import Application, MessageHandler, CommandHandler, filters

from src.handlers.message_handler import handle_message
from src.handlers.command_handler import (
    start_command,
    help_command,
    clear_command,
    error_handler
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def create_app() -> Application:
    """Create and configure the Telegram application."""
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not bot_token:
        raise ValueError("TELEGRAM_BOT_TOKEN environment variable is required")

    application = (
        Application.builder()
        .token(bot_token)
        .concurrent_updates(True)
        .build()
    )

    # Store settings in bot_data
    application.bot_data["MAX_HISTORY"] = int(os.getenv("MAX_HISTORY", "20"))

    # Add command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("clear", clear_command))

    # Add message handler (filters out commands)
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    # Add error handler
    application.add_error_handler(error_handler)

    logger.info("Bot application created successfully")
    return application