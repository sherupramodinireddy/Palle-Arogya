import logging

try:
    from deep_translator import GoogleTranslator
    from langdetect import detect
except ImportError:  # pragma: no cover
    GoogleTranslator = None
    detect = None


def translate_text(text: str, target_language: str = "en") -> str:
    """
    Translate text to target language.
    Returns original text if translation fails.
    """
    if not GoogleTranslator:
        return text

    try:
        translated = GoogleTranslator(
            source="auto",
            target=target_language
        ).translate(text)

        return translated if translated else text

    except Exception as exc:
        logging.warning("Translation failed: %s", exc)
        return text


def detect_language(text: str) -> str:
    """
    Detect language of input text.
    Returns 'en' if detection fails.
    """
    if not detect:
        return "en"

    try:
        return detect(text)

    except Exception as exc:
        logging.warning("Language detection failed: %s", exc)
        return "en"
