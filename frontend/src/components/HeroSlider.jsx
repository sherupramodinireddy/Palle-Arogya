import { useTranslation } from 'react-i18next';

const heroImage = '/healthy-village-home.svg';

function HeroSlider() {
  const { t } = useTranslation();

  return (
    <section className="hero-section single-hero-image">
      <img className="hero-main-image" src={heroImage} alt={t('hero.image_alt')} />
    </section>
  );
}

export default HeroSlider;
