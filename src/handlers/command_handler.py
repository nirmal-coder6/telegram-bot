import logging
from telegram import Update
from telegram.ext import ContextTypes

from src.conversation import ConversationManager

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command."""
    user = update.effective_user
    await update.message.reply_text(
        f"Hi {user.first_name}! 👋\n\n"
        "I'm your AI assistant powered by OpenCode ZEN.\n"
        "Just send me a message and I'll help you out.\n\n"
        "Use /help to see available commands."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command."""
    await update.message.reply_text(
        "Available commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show this help message\n"
        "/clear - Clear conversation history\n\n"
        "Just send me a message to chat!"
    )


async def clear_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /clear command."""
    user_id = update.effective_user.id

    # Get or create conversation manager
    if "conv_manager" not in context.bot_data:
        context.bot_data["conv_manager"] = ConversationManager()

    conv_manager: ConversationManager = context.bot_data["conv_manager"]
    conv_manager.clear_history(user_id)

    logger.info(f"User {user_id} cleared conversation")
    await update.message.reply_text("Conversation cleared! Starting fresh. 🗑️")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors."""
    logger.error(f"Update {update} caused error {context.error}")
    if update and update.message:
        await update.message.reply_text(
            "An unexpected error occurred. Please try again."
        )