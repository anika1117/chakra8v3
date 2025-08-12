import React from 'react';

const AboutSection = () => {
  return (
    <section className="py-24 bg-gradient-to-br from-slate-900 via-indigo-900 to-purple-900">
      <div className="max-w-7xl mx-auto px-6">
        <div className="grid lg:grid-cols-2 gap-16 items-center">
          {/* Text Content */}
          <div className="space-y-8">
            <div>
              <h2 className="text-5xl font-bold mb-6 bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
                The Ancient Strategy
              </h2>
              <div className="w-24 h-1 bg-gradient-to-r from-gold-400 to-transparent mb-8"></div>
            </div>

            <div className="space-y-6 text-gray-300">
              <p className="text-xl leading-relaxed">
                <span className="text-gold-400 font-semibold">In the Mahabharata</span>, the Chakravyuha was more than just a battle formation — it was a test of strategy, courage, and wisdom. A multi-layered spiral designed to separate the prepared from the unprepared.
              </p>
              
              <p className="text-lg leading-relaxed">
                Today, college students face their own Chakravyuha. Each semester brings new challenges: complex assignments, competitive coding, financial pressures, social dynamics, and the constant need to upgrade skills.
              </p>

              <p className="text-lg leading-relaxed">
                <span className="text-indigo-400 font-semibold">Chakra8</span> transforms this ancient wisdom into modern solutions. Eight powerful modules that work together, helping you navigate every layer of college life with strategy, support, and strength.
              </p>

              <div className="pt-6">
                <div className="flex items-center space-x-4 text-sm text-gray-400">
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 rounded-full bg-gold-400"></div>
                    <span>Ancient Wisdom</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 rounded-full bg-indigo-400"></div>
                    <span>Modern Solutions</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 rounded-full bg-purple-400"></div>
                    <span>Student Success</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Spiral Animation */}
          <div className="relative flex justify-center items-center">
            <div className="relative w-96 h-96">
              {/* Cultural Background Image */}
              <div className="absolute inset-0 rounded-full overflow-hidden">
                <img 
                  src="https://images.unsplash.com/photo-1725046908999-195118679132?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHwzfHxjaGFrcmF2eXVoYSUyMHNwaXJhbHxlbnwwfHx8fDE3NTUwMTI4MjF8MA&ixlib=rb-4.1.0&q=85"
                  alt="Ancient Chakra Design"
                  className="w-full h-full object-cover opacity-60"
                />
                <div className="absolute inset-0 bg-gradient-to-br from-indigo-900/70 to-purple-900/70 backdrop-blur-sm"></div>
              </div>

              {/* Animated Rings */}
              <div className="absolute inset-0">
                {[0, 1, 2, 3, 4, 5, 6, 7].map((index) => (
                  <div
                    key={index}
                    className={`absolute border border-gold-400/30 rounded-full animate-spin-slow`}
                    style={{
                      width: `${100 - index * 12}%`,
                      height: `${100 - index * 12}%`,
                      top: `${index * 6}%`,
                      left: `${index * 6}%`,
                      animationDuration: `${20 + index * 5}s`,
                      animationDirection: index % 2 ? 'reverse' : 'normal'
                    }}
                  >
                    <div className={`w-2 h-2 bg-gold-400 rounded-full absolute -top-1 left-1/2 transform -translate-x-1/2 ${index % 2 ? 'animate-pulse' : ''}`}></div>
                  </div>
                ))}
              </div>

              {/* Center Glow */}
              <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
                <div className="w-16 h-16 rounded-full bg-gradient-radial from-gold-400 to-transparent animate-pulse opacity-80"></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default AboutSection;