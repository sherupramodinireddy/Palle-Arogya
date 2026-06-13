import { useTranslation } from 'react-i18next';

function DoctorCards({ doctors }) {
  const { t } = useTranslation();
  const mapsUrl = doctors?.find((doctor) => doctor.maps_url)?.maps_url;

  if (!doctors || doctors.length === 0) {
    return (
      <section className="doctor-section empty-state">
        <h3>{t('doctors.title')}</h3>
        <p>{t('doctors.empty_desc')}</p>
      </section>
    );
  }

  return (
    <section className="doctor-section">
      <div className="section-header">
        <h3>{t('doctors.title')}</h3>
        <p>{t('doctors.open_maps_desc')}</p>
      </div>
      {mapsUrl && (
        <a className="button primary maps-button" href={mapsUrl} target="_blank" rel="noreferrer">
          {t('doctors.open_maps_btn')}
        </a>
      )}
    </section>
  );
}

export default DoctorCards;