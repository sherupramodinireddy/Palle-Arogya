import { useTranslation } from 'react-i18next';

function FirstAid() {
  const { t } = useTranslation();
  const topics = t('first_aid.cards', { returnObjects: true });

  return (
    <main className="page-container content-page">
      <section className="page-hero compact-hero">
        <p className="eyebrow">{t('first_aid.eyebrow')}</p>
        <h1>{t('first_aid.title')}</h1>
        <p>{t('first_aid.subtitle')}</p>
      </section>

      <section className="education-grid">
        {topics.map((topic) => (
          <article key={topic.title} className="education-card first-aid-card">
            <div className="content-card-header">
              <div className="content-icon" aria-hidden="true">{topic.icon}</div>
              <div>
                <h2>{topic.title}</h2>
                <p>{topic.description}</p>
              </div>
            </div>
            <ul className="guidance-list">
              {topic.points.map((point) => <li key={point}>{point}</li>)}
            </ul>
          </article>
        ))}
      </section>

      <section className="safety-note" role="note">
        <strong>{t('first_aid.note_title')}</strong>
        <p>{t('first_aid.note_copy')}</p>
      </section>
    </main>
  );
}

export default FirstAid;
