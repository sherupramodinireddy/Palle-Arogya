import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

import en from './locales/en/en_translation.json';
import te from './locales/te/te_translation.json';
import hi from './locales/hi/hi_translation.json';

i18n.use(initReactI18next).init({
  resources: {
    en: { translation: en },
    te: { translation: te },
    hi: { translation: hi },
  },
  lng: 'en',
  fallbackLng: 'en',
  interpolation: {
    escapeValue: false,
  },
});

export default i18n;
