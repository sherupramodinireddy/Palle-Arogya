import { useState } from 'react';
import { useTranslation } from 'react-i18next';

function HealthEducation() {
  const { t } = useTranslation();
  const cards = t('health_education.cards', { returnObjects: true });
  const [expanded, setExpanded] = useState(cards[0]?.title || '');

  return (
    <main className="page-container content-page">
      <section className="page-hero compact-hero">
        <p className="eyebrow">{t('health_education.eyebrow')}</p>
        <h1>{t('health_education.title')}</h1>
        <p>{t('health_education.subtitle')}</p>
      </section>

      <section className="education-grid">
        {cards.map((card) => {
          const isOpen = expanded === card.title;
          return (
            <article key={card.title} className="education-card">
              <div className="content-card-header">
                <div className="content-icon" aria-hidden="true">{card.icon}</div>
                <div>
                  <h2>{card.title}</h2>
                  <p>{card.description}</p>
                </div>
              </div>
              {isOpen && (
                <ul className="guidance-list">
                  {card.points.map((point) => <li key={point}>{point}</li>)}
                </ul>
              )}
              <button type="button" className="button panel-secondary" onClick={() => setExpanded(isOpen ? '' : card.title)}>
                {isOpen ? t('common.show_less') : t('common.expand')}
              </button>
            </article>
          );
        })}
      </section>
    </main>
  );
}

export default HealthEducation;
