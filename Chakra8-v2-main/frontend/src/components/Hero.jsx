import React from 'react';
import { Button } from './ui/button';
import { heroContent } from '../mockData';

const Hero = ({ onExploreModules, onJoinNow }) => {
  return (
    <section className="relative min-h-screen flex items-center justify-center overflow-hidden">
      {/* Background Image with Overlay */}
      <div className="absolute inset-0 z-0">
        <img 
          src="https://images.unsplash.com/photo-1538324976765-5e3b15dd9793?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHwxfHxjaGFrcmF2eXVoYSUyMHNwaXJhbHxlbnwwfHx8fDE3NTUwMTI4MjF8MA&ixlib=rb-4.1.0&q=85"
          alt="Chakravyuha Spiral"
          className="w-full h-full object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-br from-indigo-900/80 via-purple-900/60 to-blue-900/80"></div>
      </div>

      {/* Glowing Chakra Animation */}
      <div className="absolute inset-0 z-10 pointer-events-none">
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
          <div className="w-96 h-96 rounded-full border-2 border-gold-400/30 animate-spin-slow">
            <div className="w-full h-full rounded-full border-2 border-gold-400/20 animate-pulse">
              <div className="w-full h-full rounded-full bg-gradient-radial from-gold-400/10 to-transparent animate-ping"></div>
            </div>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="relative z-20 max-w-6xl mx-auto px-6 text-center">
        <div className="backdrop-blur-md bg-white/10 rounded-3xl p-12 border border-white/20 shadow-2xl">
          <h1 className="text-6xl md:text-8xl font-bold mb-8 bg-gradient-to-r from-gold-400 via-yellow-300 to-gold-500 bg-clip-text text-transparent">
            Chakra8
          </h1>
          
          <p className="text-2xl md:text-3xl font-semibold text-gold-200 mb-8 leading-relaxed">
            {heroContent.tagline}
          </p>

          <div className="max-w-4xl mx-auto mb-12">
            <p className="text-lg md:text-xl text-gray-200 leading-relaxed whitespace-pre-line">
              {heroContent.intro}
            </p>
          </div>

          <div className="flex flex-col sm:flex-row gap-6 justify-center">
            <Button 
              onClick={onExploreModules}
              size="lg"
              className="px-12 py-6 text-lg font-semibold bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 border-0 rounded-full shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105"
            >
              Explore Modules
            </Button>
            <Button 
              onClick={onJoinNow}
              size="lg" 
              variant="outline"
              className="px-12 py-6 text-lg font-semibold border-2 border-gold-400 text-gold-400 hover:bg-gold-400 hover:text-indigo-900 rounded-full shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105"
            >
              Join Now
            </Button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero;