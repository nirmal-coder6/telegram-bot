import logging
from telegram import Update
from telegram.ext import ContextTypes

from src.api_client import OpenCodeClient
from src.conversation import ConversationManager

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a helpful, intelligent AI assistant.
Be concise, accurate, and friendly.
Provide practical answers and avoid unnecessary jargon."""


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming text messages."""
    user = update.effective_user
    message_text = update.message.text

    if not message_text or not message_text.strip():
        return

    logger.info(f"Message from user {user.id}: {message_text[:50]}...")

    # Send "typing" action
    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action="typing"
    )

    try:
        # Get or create API client
        if "api_client" not in context.bot_data:
            context.bot_data["api_client"] = OpenCodeClient()

        # Get or create conversation manager
        if "conv_manager" not in context.bot_data:
            context.bot_data["conv_manager"] = ConversationManager(
                max_history=int(context.bot_data.get("MAX_HISTORY", 20))
            )

        api_client: OpenCodeClient = context.bot_data["api_client"]
        conv_manager: ConversationManager = context.bot_data["conv_manager"]

        # Add user message to history
        conv_manager.add_message(user.id, "user", message_text)

        # Get conversation history
        messages = conv_manager.get_history(user.id)

        # Get AI response
        response = await api_client.chat(messages, SYSTEM_PROMPT)

        # Add assistant response to history
        conv_manager.add_message(user.id, "assistant", response)

        # Send response
        await update.message.reply_text(response, parse_mode=None)

        logger.info(f"Response sent to user {user.id}")

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        await update.message.reply_text(
            "Bot configuration error. Please contact the administrator."
        )
    except Exception as e:
        logger.exception(f"Error handling message: {e}")
        await update.message.reply_text(
            "Sorry, I encountered an error. Please try again later."
        )