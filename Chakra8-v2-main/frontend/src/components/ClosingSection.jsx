import React from 'react';
import { Button } from './ui/button';
import { closingContent } from '../mockData';
import { Sword, Shield, Crown } from 'lucide-react';

const ClosingSection = ({ onJoinNow }) => {
  return (
    <section className="py-24 bg-gradient-to-br from-slate-900 via-indigo-900 to-purple-900 relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute inset-0 opacity-5">
        <div className="absolute top-1/4 left-1/4 w-64 h-64 rounded-full bg-gradient-radial from-gold-400 to-transparent animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-48 h-48 rounded-full bg-gradient-radial from-purple-400 to-transparent animate-pulse delay-1000"></div>
      </div>

      <div className="relative max-w-6xl mx-auto px-6 text-center">
        {/* Victory Symbols */}
        <div className="flex justify-center space-x-8 mb-12">
          <div className="flex flex-col items-center group">
            <div className="w-16 h-16 rounded-full bg-gradient-to-br from-gold-400/20 to-yellow-400/20 flex items-center justify-center border border-gold-400/30 group-hover:border-gold-400/50 transition-colors duration-300 backdrop-blur-sm">
              <Sword className="w-8 h-8 text-gold-400 group-hover:text-yellow-300 transition-colors duration-300" />
            </div>
            <span className="text-sm text-gold-400 mt-2 font-medium">Skill</span>
          </div>
          
          <div className="flex flex-col items-center group">
            <div className="w-16 h-16 rounded-full bg-gradient-to-br from-indigo-400/20 to-purple-400/20 flex items-center justify-center border border-indigo-400/30 group-hover:border-indigo-400/50 transition-colors duration-300 backdrop-blur-sm">
              <Shield className="w-8 h-8 text-indigo-400 group-hover:text-purple-300 transition-colors duration-300" />
            </div>
            <span className="text-sm text-indigo-400 mt-2 font-medium">Strategy</span>
          </div>
          
          <div className="flex flex-col items-center group">
            <div className="w-16 h-16 rounded-full bg-gradient-to-br from-purple-400/20 to-pink-400/20 flex items-center justify-center border border-purple-400/30 group-hover:border-purple-400/50 transition-colors duration-300 backdrop-blur-sm">
              <Crown className="w-8 h-8 text-purple-400 group-hover:text-pink-300 transition-colors duration-300" />
            </div>
            <span className="text-sm text-purple-400 mt-2 font-medium">Victory</span>
          </div>
        </div>

        {/* Main Content */}
        <div className="backdrop-blur-md bg-white/5 rounded-3xl p-12 border border-white/10 shadow-2xl">
          <h2 className="text-4xl md:text-5xl font-bold mb-8 bg-gradient-to-r from-gold-400 via-yellow-300 to-gold-500 bg-clip-text text-transparent">
            Your Victory Awaits
          </h2>

          <div className="max-w-4xl mx-auto mb-12">
            <p className="text-xl md:text-2xl text-gray-200 leading-relaxed">
              {closingContent.punchline}
            </p>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 mb-12">
            <div className="text-center">
              <div className="text-3xl font-bold text-gold-400 mb-2">8</div>
              <div className="text-sm text-gray-400">Powerful Modules</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-indigo-400 mb-2">∞</div>
              <div className="text-sm text-gray-400">Learning Opportunities</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-purple-400 mb-2">24/7</div>
              <div className="text-sm text-gray-400">Support Available</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-emerald-400 mb-2">100%</div>
              <div className="text-sm text-gray-400">Student Focused</div>
            </div>
          </div>

          {/* Call to Action */}
          <div className="space-y-6">
            <Button 
              onClick={onJoinNow}
              size="lg"
              className="px-16 py-8 text-xl font-bold bg-gradient-to-r from-indigo-600 via-purple-600 to-indigo-700 hover:from-indigo-700 hover:via-purple-700 hover:to-indigo-800 border-0 rounded-full shadow-2xl hover:shadow-gold-400/25 transition-all duration-500 transform hover:scale-105"
            >
              {closingContent.ctaText}
            </Button>
            
            <p className="text-sm text-gray-400 max-w-2xl mx-auto">
              Join thousands of students who have already begun their journey to master the college Chakravyuha. Your transformation starts today.
            </p>
          </div>
        </div>

        {/* Bottom Decorative Elements */}
        <div className="mt-16 flex justify-center space-x-4 opacity-30">
          {[...Array(8)].map((_, index) => (
            <div 
              key={index}
              className="w-2 h-2 rounded-full bg-gold-400 animate-pulse"
              style={{ animationDelay: `${index * 0.2}s` }}
            ></div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default ClosingSection;