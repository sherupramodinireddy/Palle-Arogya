import { useTranslation } from 'react-i18next';

function FeatureCards() {
  const { t } = useTranslation();
  const cards = t('features.cards', { returnObjects: true }).filter((card) => card.icon !== 'GS');

  return (
    <div className="feature-grid">
      {cards.map((card) => (
        <article key={card.title} className="feature-card">
          <div className="feature-icon" aria-hidden="true">{card.icon}</div>
          <h3>{card.title}</h3>
          <p>{card.description}</p>
        </article>
      ))}
    </div>
  );
}

export default FeatureCards;
