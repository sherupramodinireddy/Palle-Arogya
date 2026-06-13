import { useTranslation } from 'react-i18next';

const EMERGENCY_TERMS = [
  'chest pain',
  'difficulty breathing',
  'breathing difficulty',
  'shortness of breath',
  'unconscious',
  'unconsciousness',
  'fainting',
  'stroke',
  'face drooping',
  'arm weakness',
  'speech difficulty',
  'severe bleeding',
  'heavy bleeding',
  'seizure',
  'fits',
  'severe burn',
  'severe burns',
  'snake bite',
  'सीने में दर्द',
  'सांस लेने में दिक्कत',
  'बेहोश',
  'दौरा',
  'तेज खून',
  'తీవ్ర రక్తస్రావం',
  'ఛాతి నొప్పి',
  'శ్వాస ఇబ్బంది',
];

function hasEmergencySignal(result) {
  const prediction = result?.prediction;
  const combined = [
    result?.original_text,
    ...(prediction?.symptoms || []),
    ...(prediction?.possible_diseases || []),
  ].join(' ').toLowerCase();

  return EMERGENCY_TERMS.some((term) => combined.includes(term));
}

function RiskBadge({ risk }) {
  const normalized = (risk || 'Low').toLowerCase();
  return <span className={`risk-badge ${normalized}`}>{risk || 'Low'}</span>;
}

function AnalysisCard({ result }) {
  const { t } = useTranslation();

  if (!result) {
    return (
      <section className="analysis-card empty-state">
        <h3>{t('analysis.panel_title')}</h3>
        <p>{t('analysis.empty_desc')}</p>
      </section>
    );
  }

  const { prediction } = result;
  const showEmergencyAlert = hasEmergencySignal(result);

  return (
    <div className="analysis-stack">
      {showEmergencyAlert && (
        <section className="emergency-alert" role="alert">
          <div className="emergency-icon" aria-hidden="true">!</div>
          <div>
            <h3>{t('emergency.title')}</h3>
            <p>{t('emergency.copy')}</p>
            <p>{t('emergency.action')}</p>
            <p className="emergency-disclaimer">{t('emergency.disclaimer')}</p>
          </div>
        </section>
      )}

      <section className="analysis-card">
        <div className="analysis-heading">
          <div>
            <p className="eyebrow">{t('analysis.summary_eyebrow')}</p>
            <h3>{t('analysis.summary_title')}</h3>
          </div>
          <RiskBadge risk={prediction.risk_level} />
        </div>

        <div className="summary-card">
          <span className="result-label">{t('analysis.detected_symptoms')}</span>
          <p>{prediction.symptoms.join(', ')}</p>
        </div>

        <div className="summary-card">
          <span className="result-label">{t('analysis.possible_diseases')}</span>
          <p>{prediction.possible_diseases.join(', ')}</p>
        </div>

        <div className="specialist-card">
          <span>{t('analysis.doctor_recommendation')}</span>
          <strong>{prediction.doctor_specialization}</strong>
        </div>

        <div className="advice-section">
          <h4>{t('analysis.health_advice')}</h4>
          <p>{prediction.health_advice}</p>
        </div>
      </section>
    </div>
  );
}

export default AnalysisCard;
