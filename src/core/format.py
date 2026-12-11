import telegramify_markdown as mkdn

# mengubah markdown dari gemini ke markdown yang bisa dibaca telegram

def to_telegram_markdown(text:str) -> str:
    """Ubah markdown standard (output LLM) menjadi Telegram MarkdownV2 yang valid"""
    return mkdn.markdownify(text)

