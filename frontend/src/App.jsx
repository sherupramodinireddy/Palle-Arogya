import { Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar.jsx';
import Home from './pages/Home.jsx';
import HealthAssistant from './pages/HealthAssistant.jsx';
import HealthEducation from './pages/HealthEducation.jsx';
import MaternalChildCare from './pages/MaternalChildCare.jsx';
import FirstAid from './pages/FirstAid.jsx';

function App() {
  return (
    <div className="app-shell">
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/health-assistant" element={<HealthAssistant />} />
        <Route path="/health-education" element={<HealthEducation />} />
        <Route path="/maternal-child-care" element={<MaternalChildCare />} />
        <Route path="/first-aid" element={<FirstAid />} />
      </Routes>
    </div>
  );
}

export default App;
