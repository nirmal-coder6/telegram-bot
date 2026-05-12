import asyncio
import logging
import sys
from dotenv import load_dotenv
from src.bot import create_app

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main():
    """Main entry point."""
    try:
        app = create_app()
        logger.info("Starting bot...")

        # Run with webhooks or use a different approach for Python 3.14
        app.run_polling(
            drop_pending_updates=True,
            allowed_updates=["message", "edited_message"]
        )

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        print("\nError: Missing required environment variables.")
        print("Please copy config.env.example to .env and fill in your values.")
        sys.exit(1)

    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()