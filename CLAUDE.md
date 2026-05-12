# Telegram AI Assistant Bot

## Project Overview
- **Project name**: Telegram AI Assistant
- **Type**: Production Telegram bot with AI integration
- **Core functionality**: AI-powered conversation bot using OpenCode ZEN API
- **Target users**: Telegram users seeking AI assistance

## Technical Stack
- **Language**: Python 3.10+
- **Bot Framework**: python-telegram-bot (async)
- **AI Provider**: OpenCode ZEN API (free models only)
- **Environment**: Environment variables for secrets

## Key Features
1. **Async message handling** - Fast response to Telegram messages
2. **Error handling** - Graceful error recovery with user feedback
3. **Flood protection** - Rate limiting to avoid Telegram API limits
4. **Retry logic** - Automatic retry on transient failures
5. **Conversation context** - Maintains user conversation history
6. **Command support** - /start, /help, /clear commands

## Configuration
- `TELEGRAM_BOT_TOKEN` - Telegram Bot API token (from @BotFather)
- `OPENCODE_API_KEY` - OpenCode ZEN API key
- `OPENCODE_BASE_URL` - OpenCode API endpoint (default: https://opencode.zenu.com.cn)
- `OPENCODE_MODEL` - Model to use (default: deepseek-chat)
- `MAX_HISTORY` - Maximum conversation history length (default: 20)
- `MAX_RETRIES` - Maximum retry attempts (default: 3)

## Project Structure
```
telegram-bot/
├── CLAUDE.md
├── requirements.txt
├── config.env.example
├── src/
│   ├── __init__.py
│   ├── bot.py
│   ├── api_client.py
│   ├── conversation.py
│   └── handlers/
│       ├── __init__.py
│       ├── message_handler.py
│       └── command_handler.py
└── main.py
```

## Commands
- `/start` - Welcome message and bot info
- `/help` - Help information
- `/clear` - Clear conversation history

## Security
- All secrets stored in environment variables
- No hardcoded API keys
- Request validation
- Input sanitization