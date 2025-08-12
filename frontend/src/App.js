import React, { useState, useRef, useEffect } from 'react';
import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Toaster } from './components/ui/sonner';

// Components
import Hero from './components/Hero';
import AboutSection from './components/AboutSection';
import ModulesShowcase from './components/ModulesShowcase';
import SpiralNavigation from './components/SpiralNavigation';
import ClosingSection from './components/ClosingSection';
import Footer from './components/Footer';
import RegistrationModal from './components/RegistrationModal';

// Services
import { apiService } from './services/api';

const Home = () => {
  const [isRegistrationOpen, setIsRegistrationOpen] = useState(false);
  
  // Refs for smooth scrolling
  const modulesRef = useRef(null);
  const aboutRef = useRef(null);
  const navigationRef = useRef(null);
  const joinRef = useRef(null);

  useEffect(() => {
    // Track page view on component mount
    trackPageView('home');
    
    // Health check on app start
    checkBackendHealth();
  }, []);

  const checkBackendHealth = async () => {
    try {
      await apiService.healthCheck();
      console.log('✅ Backend is healthy and connected');
    } catch (error) {
      console.warn('⚠️ Backend health check failed:', error.message);
    }
  };

  const trackPageView = async (page) => {
    try {
      await apiService.trackPageView({
        page,
        metadata: {
          timestamp: new Date().toISOString(),
          userAgent: navigator.userAgent,
          referrer: document.referrer || 'direct',
        }
      });
    } catch (error) {
      // Analytics failures should not break the app
      console.warn('Failed to track page view:', error.message);
    }
  };

  const scrollToSection = (ref) => {
    ref.current?.scrollIntoView({ 
      behavior: 'smooth',
      block: 'start'
    });
  };

  const handleExploreModules = () => {
    scrollToSection(modulesRef);
    trackPageView('modules');
  };

  const handleJoinNow = () => {
    setIsRegistrationOpen(true);
    trackPageView('registration_modal');
  };

  const handleModuleClick = (moduleId) => {
    // Scroll to modules section and highlight the specific module
    scrollToSection(modulesRef);
    
    // Track module interaction
    apiService.trackModuleEngagement(moduleId, {
      userId: 'anonymous', // In a real app, you'd get this from auth context
      moduleId: moduleId,
      action: 'navigation_click',
    });

    // Add slight delay for smooth scroll completion
    setTimeout(() => {
      const moduleElement = document.getElementById(`module-${moduleId}`);
      if (moduleElement) {
        moduleElement.scrollIntoView({ 
          behavior: 'smooth', 
          block: 'center' 
        });
      }
    }, 500);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white overflow-x-hidden">
      {/* Hero Section */}
      <Hero 
        onExploreModules={handleExploreModules}
        onJoinNow={handleJoinNow}
      />

      {/* About Section */}
      <div ref={aboutRef} id="about">
        <AboutSection />
      </div>

      {/* Modules Showcase */}
      <div ref={modulesRef} id="modules">
        <ModulesShowcase />
      </div>

      {/* Interactive Spiral Navigation */}
      <div ref={navigationRef} id="navigation">
        <SpiralNavigation onModuleClick={handleModuleClick} />
      </div>

      {/* Closing Section */}
      <div ref={joinRef} id="join">
        <ClosingSection onJoinNow={handleJoinNow} />
      </div>

      {/* Footer */}
      <Footer />

      {/* Registration Modal */}
      <RegistrationModal 
        isOpen={isRegistrationOpen}
        onClose={() => setIsRegistrationOpen(false)}
      />

      {/* Toast Notifications */}
      <Toaster 
        position="top-right"
        richColors
        closeButton
      />
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;