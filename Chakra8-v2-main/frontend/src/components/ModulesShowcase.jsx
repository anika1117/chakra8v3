import React, { useState, useEffect } from 'react';
import { Card, CardContent } from './ui/card';
import { Skeleton } from './ui/skeleton';
import { 
  Users, Code, Repeat, Heart, Calculator, Target, Puzzle, Flag 
} from 'lucide-react';
import { apiService } from '../services/api';

const iconMap = {
  users: Users,
  code: Code,
  repeat: Repeat,
  heart: Heart,
  calculator: Calculator,
  target: Target,
  puzzle: Puzzle,
  flag: Flag
};

const ModulesShowcase = () => {
  const [modules, setModules] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadModules();
  }, []);

  const loadModules = async () => {
    try {
      setIsLoading(true);
      setError(null);
      const modulesData = await apiService.getModules();
      setModules(modulesData);
    } catch (err) {
      setError('Failed to load modules');
      console.error('Failed to load modules:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleModuleClick = async (moduleId) => {
    // Track module engagement
    await apiService.trackModuleEngagement(moduleId, {
      userId: 'anonymous', // In a real app, you'd get this from auth context
      moduleId: moduleId,
      action: 'click',
    });
  };

  if (isLoading) {
    return (
      <section className="py-24 bg-gradient-to-b from-slate-950 to-indigo-950">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-20">
            <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
              Eight Layers of Power
            </h2>
            <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mx-auto mb-8"></div>
            <p className="text-xl text-gray-300 max-w-3xl mx-auto">
              Loading the powerful modules...
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {[...Array(8)].map((_, index) => (
              <Card key={index} className="h-full bg-gradient-to-br from-slate-800/50 to-slate-900/50 backdrop-blur-md border border-white/10">
                <CardContent className="p-8">
                  <div className="flex flex-col items-center text-center space-y-6">
                    <Skeleton className="w-16 h-16 rounded-full bg-slate-700" />
                    <div className="space-y-2">
                      <Skeleton className="w-32 h-6 bg-slate-700" />
                      <Skeleton className="w-24 h-4 bg-slate-700" />
                    </div>
                    <div className="space-y-2">
                      <Skeleton className="w-full h-4 bg-slate-700" />
                      <Skeleton className="w-full h-4 bg-slate-700" />
                      <Skeleton className="w-3/4 h-4 bg-slate-700" />
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>
    );
  }

  if (error) {
    return (
      <section className="py-24 bg-gradient-to-b from-slate-950 to-indigo-950">
        <div className="max-w-7xl mx-auto px-6 text-center">
          <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
            Eight Layers of Power
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mx-auto mb-8"></div>
          <div className="text-red-400 mb-4">⚠️ {error}</div>
          <button 
            onClick={loadModules}
            className="px-6 py-2 bg-gold-400 text-black rounded-lg hover:bg-gold-500 transition-colors"
          >
            Retry Loading
          </button>
        </div>
      </section>
    );
  }

  return (
    <section className="py-24 bg-gradient-to-b from-slate-950 to-indigo-950">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-20">
          <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
            Eight Layers of Power
          </h2>
          <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mx-auto mb-8"></div>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            Navigate the college Chakravyuha with these powerful modules, each designed to strengthen a different aspect of your student journey.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {modules.map((module, index) => {
            const IconComponent = iconMap[module.icon];
            
            return (
              <div
                key={module.id}
                className="group relative"
                style={{ 
                  animationDelay: `${index * 0.1}s` 
                }}
              >
                <Card 
                  className="h-full bg-gradient-to-br from-slate-800/50 to-slate-900/50 backdrop-blur-md border border-white/10 hover:border-gold-400/30 transition-all duration-500 transform hover:scale-105 hover:-translate-y-2 cursor-pointer overflow-hidden"
                  onClick={() => handleModuleClick(module.id)}
                >
                  {/* Gradient Background Animation */}
                  <div className={`absolute inset-0 bg-gradient-to-br ${module.color} opacity-0 group-hover:opacity-10 transition-opacity duration-500`}></div>
                  
                  <CardContent className="p-8 relative z-10">
                    <div className="flex flex-col items-center text-center space-y-6">
                      {/* Icon with Glow */}
                      <div className="relative">
                        <div className={`absolute inset-0 bg-gradient-to-br ${module.color} rounded-full blur-lg opacity-0 group-hover:opacity-50 transition-opacity duration-500 scale-125`}></div>
                        <div className="relative w-16 h-16 rounded-full bg-gradient-to-br from-slate-700 to-slate-800 flex items-center justify-center border border-white/10 group-hover:border-gold-400/30 transition-colors duration-300">
                          <IconComponent className="w-8 h-8 text-gold-400 group-hover:text-white transition-colors duration-300" />
                        </div>
                      </div>

                      {/* Title and Subtitle */}
                      <div>
                        <h3 className="text-2xl font-bold text-white mb-2 group-hover:text-gold-400 transition-colors duration-300">
                          {module.title}
                        </h3>
                        <p className="text-sm font-medium text-gold-400 mb-4 opacity-80">
                          {module.subtitle}
                        </p>
                      </div>

                      {/* Description */}
                      <p className="text-sm text-gray-300 leading-relaxed line-clamp-6 group-hover:text-gray-200 transition-colors duration-300">
                        {module.description}
                      </p>

                      {/* Features */}
                      {module.features && module.features.length > 0 && (
                        <div className="opacity-0 group-hover:opacity-100 transition-opacity duration-500">
                          <div className="text-xs text-gold-400 font-semibold mb-2">Key Features:</div>
                          <div className="flex flex-wrap gap-1">
                            {module.features.slice(0, 2).map((feature, idx) => (
                              <span key={idx} className="text-xs bg-gold-400/10 text-gold-400 px-2 py-1 rounded-full">
                                {feature}
                              </span>
                            ))}
                          </div>
                        </div>
                      )}

                      {/* Layer Number */}
                      <div className="absolute top-4 right-4">
                        <div className="w-8 h-8 rounded-full bg-gold-400/20 flex items-center justify-center border border-gold-400/30">
                          <span className="text-xs font-bold text-gold-400">{module.id}</span>
                        </div>
                      </div>
                    </div>
                  </CardContent>

                  {/* Hover Glow Effect */}
                  <div className="absolute inset-0 bg-gradient-to-br from-gold-400/0 via-transparent to-indigo-500/0 group-hover:from-gold-400/5 group-hover:to-indigo-500/5 transition-all duration-500 pointer-events-none"></div>
                </Card>
              </div>
            );
          })}
        </div>

        {/* Strategic Navigation Hint */}
        <div className="text-center mt-16">
          <p className="text-gray-400 italic">
            "Like Abhimanyu learned to enter the Chakravyuha, you too can master each layer with the right strategy."
          </p>
        </div>
      </div>
    </section>
  );
};

export default ModulesShowcase;