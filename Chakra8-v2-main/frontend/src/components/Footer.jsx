import React from 'react';
import { Github, Twitter, Linkedin, Mail, Heart } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-gradient-to-br from-slate-950 to-indigo-950 border-t border-gold-400/10">
      <div className="max-w-7xl mx-auto px-6 py-16">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-12">
          {/* Brand Section */}
          <div className="md:col-span-2">
            <div className="mb-6">
              <h3 className="text-3xl font-bold bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
                Chakra8
              </h3>
              <p className="text-gray-400 mt-2">The 8-Module Student Chakravyuha</p>
            </div>
            
            <p className="text-gray-300 leading-relaxed mb-6 max-w-md">
              Empowering students to navigate the complexities of college life with ancient wisdom and modern solutions. Break through every layer, emerge victorious.
            </p>

            <div className="flex items-center text-gray-400 text-sm">
              <span>Built with</span>
              <Heart className="w-4 h-4 text-red-400 mx-2" />
              <span>for student success</span>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-lg font-semibold text-white mb-6">Quick Links</h4>
            <ul className="space-y-3">
              <li><a href="#about" className="text-gray-400 hover:text-gold-400 transition-colors duration-300">About Chakravyuha</a></li>
              <li><a href="#modules" className="text-gray-400 hover:text-gold-400 transition-colors duration-300">8 Modules</a></li>
              <li><a href="#navigation" className="text-gray-400 hover:text-gold-400 transition-colors duration-300">Spiral Navigation</a></li>
              <li><a href="#join" className="text-gray-400 hover:text-gold-400 transition-colors duration-300">Join Warriors</a></li>
            </ul>
          </div>

          {/* Contact & Social */}
          <div>
            <h4 className="text-lg font-semibold text-white mb-6">Connect</h4>
            <div className="space-y-4">
              <a 
                href="mailto:warriors@chakra8.edu" 
                className="flex items-center space-x-3 text-gray-400 hover:text-gold-400 transition-colors duration-300"
              >
                <Mail className="w-4 h-4" />
                <span>warriors@chakra8.edu</span>
              </a>
              
              <div className="flex space-x-4 pt-2">
                <a 
                  href="#" 
                  className="p-2 rounded-full bg-slate-800 hover:bg-gold-400/20 text-gray-400 hover:text-gold-400 transition-all duration-300 transform hover:scale-110"
                >
                  <Github className="w-5 h-5" />
                </a>
                <a 
                  href="#" 
                  className="p-2 rounded-full bg-slate-800 hover:bg-gold-400/20 text-gray-400 hover:text-gold-400 transition-all duration-300 transform hover:scale-110"
                >
                  <Twitter className="w-5 h-5" />
                </a>
                <a 
                  href="#" 
                  className="p-2 rounded-full bg-slate-800 hover:bg-gold-400/20 text-gray-400 hover:text-gold-400 transition-all duration-300 transform hover:scale-110"
                >
                  <Linkedin className="w-5 h-5" />
                </a>
              </div>
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="border-t border-gold-400/10 mt-12 pt-8 flex flex-col md:flex-row justify-between items-center">
          <div className="text-gray-400 text-sm">
            © 2025 Chakra8. All rights reserved. | Inspired by ancient wisdom, built for modern warriors.
          </div>
          
          <div className="flex items-center space-x-6 mt-4 md:mt-0">
            <a href="#" className="text-gray-400 hover:text-gold-400 text-sm transition-colors duration-300">Privacy Policy</a>
            <a href="#" className="text-gray-400 hover:text-gold-400 text-sm transition-colors duration-300">Terms of Service</a>
            <a href="#" className="text-gray-400 hover:text-gold-400 text-sm transition-colors duration-300">Support</a>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;