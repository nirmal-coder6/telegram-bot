import logging
from collections import defaultdict
from typing import Optional

logger = logging.getLogger(__name__)


class ConversationManager:
    """Manages conversation history for each user."""

    def __init__(self, max_history: int = 20):
        self.max_history = max_history
        self.conversations: dict[int, list[dict]] = defaultdict(list)

    def add_message(self, user_id: int, role: str, content: str):
        """Add a message to user's conversation history."""
        self.conversations[user_id].append({
            "role": role,
            "content": content
        })

        # Trim history if it exceeds max
        if len(self.conversations[user_id]) > self.max_history:
            # Keep system prompt if exists, then trim oldest messages
            trimmed = self.conversations[user_id][-self.max_history:]
            self.conversations[user_id] = trimmed

    def get_history(self, user_id: int) -> list[dict]:
        """Get conversation history for a user."""
        return self.conversations[user_id].copy()

    def clear_history(self, user_id: int):
        """Clear conversation history for a user."""
        if user_id in self.conversations:
            self.conversations[user_id] = []
            logger.info(f"Cleared conversation history for user {user_id}")

    def has_history(self, user_id: int) -> bool:
        """Check if user has conversation history."""
        return user_id in self.conversations and len(self.conversations[user_id]) > 0