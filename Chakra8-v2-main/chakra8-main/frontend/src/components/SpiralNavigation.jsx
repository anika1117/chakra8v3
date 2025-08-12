import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';

const SpiralNavigation = ({ onModuleClick }) => {
  const [modules, setModules] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  const spiralPositions = [
    { top: '20%', left: '50%', transform: 'translate(-50%, -50%)' }, // Module 1 - Top center
    { top: '35%', left: '70%', transform: 'translate(-50%, -50%)' }, // Module 2 - Top right
    { top: '55%', left: '80%', transform: 'translate(-50%, -50%)' }, // Module 3 - Right
    { top: '75%', left: '70%', transform: 'translate(-50%, -50%)' }, // Module 4 - Bottom right
    { top: '80%', left: '50%', transform: 'translate(-50%, -50%)' }, // Module 5 - Bottom center
    { top: '75%', left: '30%', transform: 'translate(-50%, -50%)' }, // Module 6 - Bottom left
    { top: '55%', left: '20%', transform: 'translate(-50%, -50%)' }, // Module 7 - Left
    { top: '35%', left: '30%', transform: 'translate(-50%, -50%)' }, // Module 8 - Top left
  ];

  useEffect(() => {
    loadModules();
  }, []);

  const loadModules = async () => {
    try {
      const modulesData = await apiService.getModules();
      setModules(modulesData);
    } catch (error) {
      console.error('Failed to load modules for spiral navigation:', error);
      // Fallback to basic module structure if API fails
      setModules([
        { id: 1, title: "FriendFinder", subtitle: "The Gateway" },
        { id: 2, title: "CodeTracker", subtitle: "The Skill Monitor" },
        { id: 3, title: "LearnSwap", subtitle: "The Knowledge Trade" },
        { id: 4, title: "MoodTunes+", subtitle: "The Mind Healer" },
        { id: 5, title: "SmartSplit", subtitle: "The Treasurer" },
        { id: 6, title: "CodePractice", subtitle: "The Training Ground" },
        { id: 7, title: "BrainPuzzles", subtitle: "The Mind Sharpening Arena" },
        { id: 8, title: "SmartResume", subtitle: "The Victory Flag" },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleModuleClick = async (moduleId) => {
    // Track spiral navigation clicks
    await apiService.trackModuleEngagement(moduleId, {
      userId: 'anonymous', // In a real app, you'd get this from auth context
      moduleId: moduleId,
      action: 'spiral_click',
    });

    // Call parent handler
    if (onModuleClick) {
      onModuleClick(moduleId);
    }
  };

  if (isLoading) {
    return (
      <section className="py-24 bg-gradient-to-br from-indigo-950 via-purple-950 to-slate-950 overflow-hidden">
        <div className="max-w-7xl mx-auto px-6 text-center">
          <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
            Navigate the Chakravyuha
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mx-auto mb-8"></div>
          <p className="text-xl text-gray-300">Loading navigation...</p>
        </div>
      </section>
    );
  }

  return (
    <section className="py-24 bg-gradient-to-br from-indigo-950 via-purple-950 to-slate-950 overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-16">
          <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
            Navigate the Chakravyuha
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mx-auto mb-8"></div>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            Click on each layer to dive deeper into the module. Like the ancient formation, each layer protects and strengthens the next.
          </p>
        </div>

        <div className="relative mx-auto max-w-5xl">
          {/* Strategic Background Image */}
          <div className="absolute inset-0 flex items-center justify-center opacity-20">
            <img 
              src="https://images.unsplash.com/photo-1727572337691-966f05cbf6fe?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODF8MHwxfHNlYXJjaHwxfHxiYXR0bGUlMjBzdHJhdGVneXxlbnwwfHx8fDE3NTUwMTI4MzR8MA&ixlib=rb-4.1.0&q=85"
              alt="Strategic Formation"
              className="w-96 h-96 object-cover rounded-full"
            />
          </div>

          {/* Spiral Container */}
          <div className="relative w-full h-96 md:h-[32rem]">
            {/* Connecting Lines */}
            <svg className="absolute inset-0 w-full h-full pointer-events-none opacity-30">
              <defs>
                <linearGradient id="spiralGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#fbbf24" stopOpacity="0.6" />
                  <stop offset="100%" stopColor="#8b5cf6" stopOpacity="0.3" />
                </linearGradient>
              </defs>
              {modules.slice(0, -1).map((_, index) => {
                const start = spiralPositions[index];
                const end = spiralPositions[index + 1];
                return (
                  <line
                    key={index}
                    x1={`${parseFloat(start.left)}`}
                    y1={`${parseFloat(start.top)}`}
                    x2={`${parseFloat(end.left)}`}
                    y2={`${parseFloat(end.top)}`}
                    stroke="url(#spiralGradient)"
                    strokeWidth="2"
                    strokeDasharray="5,5"
                    className="animate-pulse"
                  />
                );
              })}
            </svg>

            {/* Module Points */}
            {modules.map((module, index) => {
              const position = spiralPositions[index];
              return (
                <div
                  key={module.id}
                  className="absolute group cursor-pointer"
                  style={position}
                  onClick={() => handleModuleClick(module.id)}
                >
                  {/* Glow Effect */}
                  <div className="absolute inset-0 w-16 h-16 rounded-full bg-gradient-to-br from-gold-400/20 to-purple-600/20 blur-lg scale-150 opacity-0 group-hover:opacity-100 transition-all duration-500"></div>
                  
                  {/* Module Circle */}
                  <div className="relative w-16 h-16 rounded-full bg-gradient-to-br from-slate-700 to-slate-800 border-2 border-gold-400/50 flex items-center justify-center transform group-hover:scale-110 transition-all duration-300 shadow-xl">
                    <span className="text-lg font-bold text-gold-400 group-hover:text-white transition-colors duration-300">
                      {module.id}
                    </span>
                    
                    {/* Pulse Animation */}
                    <div className="absolute inset-0 rounded-full border-2 border-gold-400/30 animate-ping"></div>
                  </div>

                  {/* Module Label */}
                  <div className="absolute top-full mt-3 left-1/2 transform -translate-x-1/2 opacity-0 group-hover:opacity-100 transition-all duration-300 pointer-events-none">
                    <div className="bg-slate-800/90 backdrop-blur-sm rounded-lg px-3 py-2 border border-gold-400/30 shadow-lg">
                      <p className="text-xs font-semibold text-gold-400 whitespace-nowrap">
                        {module.title}
                      </p>
                      <p className="text-xs text-gray-300 whitespace-nowrap">
                        {module.subtitle}
                      </p>
                    </div>
                    <div className="absolute -top-1 left-1/2 transform -translate-x-1/2 w-2 h-2 rotate-45 bg-slate-800/90 border-l border-t border-gold-400/30"></div>
                  </div>
                </div>
              );
            })}

            {/* Center Core */}
            <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
              <div className="w-20 h-20 rounded-full bg-gradient-to-br from-gold-400/30 to-indigo-600/30 backdrop-blur-sm border border-gold-400/50 flex items-center justify-center">
                <div className="w-12 h-12 rounded-full bg-gradient-radial from-gold-400/40 to-transparent animate-pulse"></div>
              </div>
            </div>
          </div>
        </div>

        <div className="text-center mt-12">
          <p className="text-gray-400 italic max-w-2xl mx-auto">
            "Each layer of the Chakravyuha required different skills to navigate. Master all eight, and no challenge in college can defeat you."
          </p>
        </div>
      </div>
    </section>
  );
};

export default SpiralNavigation;