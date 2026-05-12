import os
import logging
import aiohttp
from typing import Optional

logger = logging.getLogger(__name__)


class OpenCodeClient:
    """Client for OpenCode ZEN API."""

    def __init__(self):
        self.api_key = os.getenv("OPENCODE_API_KEY")
        self.base_url = os.getenv("OPENCODE_BASE_URL", "https://opencode.zenu.com.cn")
        self.model = os.getenv("OPENCODE_MODEL", "deepseek-chat")
        self.timeout = int(os.getenv("REQUEST_TIMEOUT", "60"))
        self.max_retries = int(os.getenv("MAX_RETRIES", "3"))

        if not self.api_key:
            raise ValueError("OPENCODE_API_KEY environment variable is required")

    async def chat(self, messages: list[dict], system_prompt: Optional[str] = None) -> str:
        """
        Send a chat request to OpenCode ZEN API.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            system_prompt: Optional system prompt

        Returns:
            Assistant's response text
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": messages.copy()
        }

        if system_prompt:
            payload["messages"].insert(0, {"role": "system", "content": system_prompt})

        for attempt in range(self.max_retries):
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f"{self.base_url}/v1/chat/completions",
                        headers=headers,
                        json=payload,
                        timeout=aiohttp.ClientTimeout(total=self.timeout)
                    ) as response:
                        if response.status == 200:
                            data = await response.json()
                            return data["choices"][0]["message"]["content"]
                        elif response.status == 429:
                            logger.warning(f"Rate limited, attempt {attempt + 1}/{self.max_retries}")
                            await self._wait_before_retry(attempt)
                            continue
                        else:
                            error_text = await response.text()
                            logger.error(f"API error {response.status}: {error_text}")
                            raise Exception(f"API returned {response.status}")

            except aiohttp.ClientError as e:
                logger.warning(f"Network error, attempt {attempt + 1}/{self.max_retries}: {e}")
                await self._wait_before_retry(attempt)

        raise Exception("Failed to get response after max retries")

    async def _wait_before_retry(self, attempt: int):
        """Wait before retrying (exponential backoff)."""
        import asyncio
        wait_time = (2 ** attempt) * 1.0
        await asyncio.sleep(wait_time)