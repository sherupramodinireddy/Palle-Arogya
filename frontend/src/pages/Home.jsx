import { useTranslation } from "react-i18next";
import HeroSlider from '../components/HeroSlider.jsx';
import FeatureCards from '../components/FeatureCards.jsx';

function Home() {
  const { t } = useTranslation();

  return (
    <main className="page-container">
      
      <HeroSlider />

      <section className="home-section feature-section">
        <FeatureCards />
      </section>

      {/* HOW IT WORKS SECTION */}
      <section className="home-section how-it-works">
        <div className="page-header">
          <p className="eyebrow">{t("home.how_it_works")}</p>
          <h2>{t("home.steps_title")}</h2>
        </div>

        <div className="steps-grid">
          {[
            t("home.step1"),
            t("home.step2"),
            t("home.step3"),
          ].map((step, index) => (
            <div key={index} className="step-card">
              <div className="step-number">{index + 1}</div>
              <p>{step}</p>
            </div>
          ))}
        </div>
      </section>

    </main>
  );
}

export default Home;