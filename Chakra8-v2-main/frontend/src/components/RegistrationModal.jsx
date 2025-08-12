import React, { useState } from 'react';
import { Dialog, DialogContent, DialogHeader, DialogTitle } from './ui/dialog';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Label } from './ui/label';
import { useToast } from '../hooks/use-toast';
import { apiService, handleApiError } from '../services/api';
import { User, Mail, GraduationCap, Loader2 } from 'lucide-react';

const RegistrationModal = ({ isOpen, onClose }) => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    college: '',
    year: ''
  });
  const [isLoading, setIsLoading] = useState(false);
  const { toast } = useToast();

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      const result = await apiService.registerUser(formData);
      
      if (result.success) {
        toast({
          title: "Registration Successful!",
          description: result.message,
          className: "bg-gradient-to-r from-green-800 to-emerald-800 text-white border-green-700"
        });
        
        // Reset form and close modal
        setFormData({ name: '', email: '', college: '', year: '' });
        onClose();
      } else {
        toast({
          title: "Registration Failed",
          description: result.message,
          variant: "destructive"
        });
      }
    } catch (error) {
      const errorInfo = handleApiError(error);
      toast({
        title: "Registration Failed",
        description: errorInfo.message,
        variant: "destructive"
      });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Dialog open={isOpen} onOpenChange={onClose}>
      <DialogContent className="sm:max-w-md bg-gradient-to-br from-slate-800 to-slate-900 border border-gold-400/30">
        <DialogHeader>
          <DialogTitle className="text-2xl font-bold text-center bg-gradient-to-r from-gold-400 to-yellow-300 bg-clip-text text-transparent">
            Join the Chakra8 Warriors
          </DialogTitle>
          <p className="text-gray-300 text-center mt-2">
            Begin your journey to conquer the college Chakravyuha
          </p>
        </DialogHeader>

        <form onSubmit={handleSubmit} className="space-y-6 mt-6">
          {/* Name Field */}
          <div className="space-y-2">
            <Label htmlFor="name" className="text-gray-200 flex items-center space-x-2">
              <User className="w-4 h-4 text-gold-400" />
              <span>Full Name</span>
            </Label>
            <Input
              id="name"
              name="name"
              value={formData.name}
              onChange={handleInputChange}
              placeholder="Enter your full name"
              required
              disabled={isLoading}
              className="bg-slate-700 border-slate-600 text-white placeholder-gray-400 focus:border-gold-400 disabled:opacity-50"
            />
          </div>

          {/* Email Field */}
          <div className="space-y-2">
            <Label htmlFor="email" className="text-gray-200 flex items-center space-x-2">
              <Mail className="w-4 h-4 text-gold-400" />
              <span>Email Address</span>
            </Label>
            <Input
              id="email"
              name="email"
              type="email"
              value={formData.email}
              onChange={handleInputChange}
              placeholder="your.email@college.edu"
              required
              disabled={isLoading}
              className="bg-slate-700 border-slate-600 text-white placeholder-gray-400 focus:border-gold-400 disabled:opacity-50"
            />
          </div>

          {/* College Field */}
          <div className="space-y-2">
            <Label htmlFor="college" className="text-gray-200 flex items-center space-x-2">
              <GraduationCap className="w-4 h-4 text-gold-400" />
              <span>College/University</span>
            </Label>
            <Input
              id="college"
              name="college"
              value={formData.college}
              onChange={handleInputChange}
              placeholder="Your college name"
              required
              disabled={isLoading}
              className="bg-slate-700 border-slate-600 text-white placeholder-gray-400 focus:border-gold-400 disabled:opacity-50"
            />
          </div>

          {/* Year Field */}
          <div className="space-y-2">
            <Label htmlFor="year" className="text-gray-200">
              Academic Year
            </Label>
            <select
              id="year"
              name="year"
              value={formData.year}
              onChange={handleInputChange}
              required
              disabled={isLoading}
              className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md text-white focus:border-gold-400 focus:outline-none disabled:opacity-50"
            >
              <option value="">Select your year</option>
              <option value="1st Year">1st Year</option>
              <option value="2nd Year">2nd Year</option>
              <option value="3rd Year">3rd Year</option>
              <option value="4th Year">4th Year</option>
              <option value="Graduate">Graduate</option>
            </select>
          </div>

          {/* Submit Button */}
          <div className="pt-4">
            <Button
              type="submit"
              disabled={isLoading}
              className="w-full bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-semibold py-3 rounded-lg transition-all duration-300 transform hover:scale-105 disabled:scale-100 disabled:opacity-50"
            >
              {isLoading ? (
                <div className="flex items-center justify-center space-x-2">
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>Joining the Battle...</span>
                </div>
              ) : (
                "Begin Your Journey"
              )}
            </Button>
          </div>
        </form>

        <div className="text-center mt-4">
          <p className="text-xs text-gray-400">
            By joining, you agree to navigate the Chakravyuha with honor and determination.
          </p>
        </div>
      </DialogContent>
    </Dialog>
  );
};

export default RegistrationModal;