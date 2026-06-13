import { useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

function SymptomForm({ onSubmit, loading, error }) {
  const [inputText, setInputText] = useState('');
  const [recording, setRecording] = useState(false);
  const [message, setMessage] = useState('');
  const { t } = useTranslation();

  useEffect(() => {
    if (!SpeechRecognition) {
      setMessage(t('symptom_form.voice_unsupported'));
    }
  }, [t]);

  const handleVoice = () => {
    if (!SpeechRecognition) {
      setMessage(t('symptom_form.voice_unavailable'));
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = t('symptom_form.speech_lang');
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onstart = () => {
      setRecording(true);
      setMessage(t('symptom_form.voice_listening'));
    };

    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setInputText(transcript);
      setMessage(t('symptom_form.voice_captured'));
    };

    recognition.onerror = () => {
      setMessage(t('symptom_form.voice_error'));
    };

    recognition.onend = () => {
      setRecording(false);
    };

    recognition.start();
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    if (!inputText.trim()) {
      setMessage(t('symptom_form.empty_error'));
      return;
    }
    onSubmit({ text: inputText.trim() });
  };

  return (
    <section className="assistant-panel">
      <div className="panel-header">
        <p className="eyebrow">{t('symptom_form.eyebrow')}</p>
        <h2>{t('symptom_form.title')}</h2>
      </div>
      <div className="panel-copy">
        <p>{t('symptom_form.copy')}</p>
      </div>
      <div className="form-group voice-actions">
        <button type="button" className="button panel-secondary" onClick={handleVoice} disabled={recording}>
          {recording ? t('symptom_form.listening') : t('symptom_form.speak_btn')}
        </button>
      </div>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="symptoms">{t('symptom_form.label')}</label>
          <textarea
            id="symptoms"
            value={inputText}
            placeholder={t('symptom_form.placeholder')}
            onChange={(event) => setInputText(event.target.value)}
          />
        </div>
        <div className="form-actions">
          <button type="submit" className="button primary" disabled={loading}>
            {loading ? t('symptom_form.analyzing') : t('symptom_form.submit_btn')}
          </button>
          <button type="button" className="button panel-secondary" onClick={() => setInputText('')}>
            {t('symptom_form.clear_btn')}
          </button>
        </div>
      </form>
      {(message || error) && (
        <p className="form-note">{error || message}</p>
      )}
      <p className="disclaimer">{t('symptom_form.disclaimer')}</p>
    </section>
  );
}

export default SymptomForm;
