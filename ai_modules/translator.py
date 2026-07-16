from deep_translator import GoogleTranslator


def translate_text(text, target_language):
    """Translate text using Deep Translator's GoogleTranslator."""
    if not target_language:
        raise ValueError("Target language code is required for translation.")

    try:
        return GoogleTranslator(
            source='auto',
            target=target_language
        ).translate(text)

    except Exception as error:
        raise RuntimeError(f"Translation failed for '{target_language}': {error}") from error

