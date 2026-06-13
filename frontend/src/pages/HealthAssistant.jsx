import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import SymptomForm from '../components/SymptomForm.jsx';
import AnalysisCard from '../components/AnalysisCard.jsx';
import { analyzeSymptoms } from '../services/api.js';

function HealthAssistant() {
  const { i18n } = useTranslation();
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async ({ text }) => {
    setError('');
    setLoading(true);
    try {
      const response = await analyzeSymptoms({ text, language: i18n.language || 'en' });
      setResult(response);
    } catch (err) {
      setError(err.message || 'Unable to analyze symptoms right now. Please try again later.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page-container assistant-page">
      <section className="assistant-grid">
        <SymptomForm onSubmit={handleSubmit} loading={loading} error={error} />
        <div className="assistant-results">
          <AnalysisCard result={result} />
        </div>
      </section>
    </main>
  );
}

export default HealthAssistant;
