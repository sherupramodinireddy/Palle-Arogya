import { Link, useLocation } from 'react-router-dom';
import { useTranslation } from 'react-i18next';

function Navbar() {
  const location = useLocation();
  const { t, i18n } = useTranslation();
  const navItems = [
    { to: '/health-assistant', label: t('navbar.health_assistant'), icon: 'HA' },
    { to: '/health-education', label: t('navbar.health_education'), icon: 'HE' },
    { to: '/maternal-child-care', label: t('navbar.maternal_child_care'), icon: 'MC' },
    { to: '/first-aid', label: t('navbar.first_aid'), icon: 'FA' },
  ];

  return (
    <aside className="sidebar">
      <Link className="brand sidebar-brand" to="/">
        <div className="logo-circle">PA</div>
        <div>
          <p className="brand-name">{t('navbar.brand_name')}</p>
          <p className="brand-tag">{t('navbar.brand_tag')}</p>
        </div>
      </Link>

      <nav className="nav-links" aria-label={t('navbar.dashboard_menu')}>
        {navItems.map((item) => (
          <Link key={item.to} className={location.pathname === item.to ? 'active' : ''} to={item.to}>
            <span className="nav-icon" aria-hidden="true">{item.icon}</span>
            <span>{item.label}</span>
          </Link>
        ))}
      </nav>

      <div className="sidebar-footer">
        <label className="language-label" htmlFor="language-switcher">
          {t('language_switcher.label')}
        </label>
        <select
          id="language-switcher"
          value={i18n.language}
          onChange={(e) => i18n.changeLanguage(e.target.value)}
          className="language-switcher"
          aria-label={t('language_switcher.label')}
        >
          <option value="en">English</option>
          <option value="te">తెలుగు</option>
          <option value="hi">हिन्दी</option>
        </select>
      </div>
    </aside>
  );
}

export default Navbar;
