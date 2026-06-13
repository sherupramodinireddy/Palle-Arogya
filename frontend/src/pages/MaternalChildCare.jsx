import { useTranslation } from 'react-i18next';

function GuidanceCard({ item }) {
  return (
    <article className="education-card guidance-card">
      <div className="content-card-header">
        <div className="content-icon" aria-hidden="true">{item.icon}</div>
        <div>
          <h2>{item.title}</h2>
          <p>{item.description}</p>
        </div>
      </div>
      <ul className="guidance-list">
        {item.points.map((point) => <li key={point}>{point}</li>)}
      </ul>
    </article>
  );
}

function MaternalChildCare() {
  const { t } = useTranslation();
  const pregnancy = t('maternal_child.pregnancy.cards', { returnObjects: true });
  const nutrition = t('maternal_child.nutrition.cards', { returnObjects: true });

  return (
    <main className="page-container content-page">
      <section className="page-hero compact-hero">
        <p className="eyebrow">{t('maternal_child.eyebrow')}</p>
        <h1>{t('maternal_child.title')}</h1>
        <p>{t('maternal_child.subtitle')}</p>
      </section>

      <section className="content-section">
        <div className="page-header">
          <p className="eyebrow">{t('maternal_child.pregnancy.eyebrow')}</p>
          <h2>{t('maternal_child.pregnancy.title')}</h2>
        </div>
        <div className="education-grid">
          {pregnancy.map((item) => <GuidanceCard key={item.title} item={item} />)}
        </div>
      </section>

      <section className="content-section">
        <div className="page-header">
          <p className="eyebrow">{t('maternal_child.nutrition.eyebrow')}</p>
          <h2>{t('maternal_child.nutrition.title')}</h2>
        </div>
        <div className="education-grid">
          {nutrition.map((item) => <GuidanceCard key={item.title} item={item} />)}
        </div>
      </section>

      <p className="education-note">{t('maternal_child.disclaimer')}</p>
    </main>
  );
}

export default MaternalChildCare;
