import logging

try:
    import whisper
except ImportError:  # pragma: no cover
    whisper = None


def transcribe_audio(file_path: str, language: str = 'en') -> str:
    if whisper is None:
        logging.warning('Whisper is not installed; returning empty transcript')
        return ''
    try:
        model = whisper.load_model('small')
        result = model.transcribe(file_path, language=language)
        return result.get('text', '')
    except Exception as exc:
        logging.warning('Whisper transcription failed: %s', exc)
        return ''
