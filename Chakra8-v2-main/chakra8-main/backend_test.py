#!/usr/bin/env python3
"""
Comprehensive Backend API Test Suite for Chakra8
Tests all API endpoints with various scenarios including success and error cases.
"""

import requests
import json
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get the backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://student-chakravyuha.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

class Chakra8APITester:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.test_results = []
        self.created_user_id = None
        self.created_user_email = None
        
    def log_test(self, test_name, success, message, details=None):
        """Log test results"""
        result = {
            'test': test_name,
            'success': success,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        if details:
            result['details'] = details
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {message}")
        if details and not success:
            print(f"   Details: {details}")
    
    def test_health_endpoints(self):
        """Test health check endpoints"""
        print("\n=== Testing Health Endpoints ===")
        
        # Test basic health check
        try:
            response = requests.get(f"{self.base_url}/", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('message') == 'Chakra8 API is running' and data.get('status') == 'healthy':
                    self.log_test("Basic Health Check", True, "API is running and healthy")
                else:
                    self.log_test("Basic Health Check", False, "Unexpected response format", data)
            else:
                self.log_test("Basic Health Check", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Basic Health Check", False, f"Connection error: {str(e)}")
        
        # Test detailed health check
        try:
            response = requests.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'healthy' and data.get('database') == 'connected':
                    self.log_test("Database Health Check", True, "Database connection verified")
                else:
                    self.log_test("Database Health Check", False, "Database not connected properly", data)
            else:
                self.log_test("Database Health Check", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Database Health Check", False, f"Connection error: {str(e)}")
    
    def test_modules_endpoints(self):
        """Test module-related endpoints"""
        print("\n=== Testing Module Endpoints ===")
        
        # Test get all modules
        try:
            response = requests.get(f"{self.base_url}/modules", timeout=10)
            if response.status_code == 200:
                modules = response.json()
                if isinstance(modules, list) and len(modules) == 8:
                    # Verify all 8 modules are present
                    module_titles = [m.get('title') for m in modules]
                    expected_modules = ['FriendFinder', 'CodeTracker', 'LearnSwap', 'MoodTunes+', 
                                      'SmartSplit', 'CodePractice', 'BrainPuzzles', 'SmartResume']
                    
                    if all(title in module_titles for title in expected_modules):
                        self.log_test("Get All Modules", True, f"Retrieved all 8 modules successfully")
                        
                        # Verify module structure
                        sample_module = modules[0]
                        required_fields = ['id', 'title', 'subtitle', 'icon', 'description', 'color', 'features']
                        if all(field in sample_module for field in required_fields):
                            self.log_test("Module Data Structure", True, "All required fields present")
                        else:
                            missing = [f for f in required_fields if f not in sample_module]
                            self.log_test("Module Data Structure", False, f"Missing fields: {missing}")
                    else:
                        missing = [title for title in expected_modules if title not in module_titles]
                        self.log_test("Get All Modules", False, f"Missing modules: {missing}")
                else:
                    self.log_test("Get All Modules", False, f"Expected 8 modules, got {len(modules) if isinstance(modules, list) else 'non-list'}")
            else:
                self.log_test("Get All Modules", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Get All Modules", False, f"Connection error: {str(e)}")
        
        # Test individual module retrieval (test modules 1-8)
        for module_id in range(1, 9):
            try:
                response = requests.get(f"{self.base_url}/modules/{module_id}", timeout=10)
                if response.status_code == 200:
                    module = response.json()
                    if module.get('id') == module_id:
                        self.log_test(f"Get Module {module_id}", True, f"Retrieved {module.get('title', 'Unknown')}")
                    else:
                        self.log_test(f"Get Module {module_id}", False, f"ID mismatch: expected {module_id}, got {module.get('id')}")
                elif response.status_code == 404:
                    self.log_test(f"Get Module {module_id}", False, "Module not found")
                else:
                    self.log_test(f"Get Module {module_id}", False, f"HTTP {response.status_code}")
            except Exception as e:
                self.log_test(f"Get Module {module_id}", False, f"Connection error: {str(e)}")
        
        # Test non-existent module
        try:
            response = requests.get(f"{self.base_url}/modules/999", timeout=10)
            if response.status_code == 404:
                self.log_test("Get Non-existent Module", True, "Correctly returned 404 for invalid module")
            else:
                self.log_test("Get Non-existent Module", False, f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("Get Non-existent Module", False, f"Connection error: {str(e)}")
    
    def test_user_registration(self):
        """Test user registration endpoint"""
        print("\n=== Testing User Registration ===")
        
        # Generate unique test data
        unique_id = str(uuid.uuid4())[:8]
        test_user = {
            "name": f"Arjun Sharma {unique_id}",
            "email": f"arjun.sharma.{unique_id}@iitdelhi.ac.in",
            "college": "Indian Institute of Technology Delhi",
            "year": "3rd Year B.Tech"
        }
        
        # Test successful registration
        try:
            response = requests.post(f"{self.base_url}/users/register", 
                                   json=test_user, 
                                   headers={'Content-Type': 'application/json'},
                                   timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('user'):
                    user = data['user']
                    self.created_user_id = user.get('id')
                    self.created_user_email = user.get('email')
                    self.log_test("User Registration Success", True, f"User {user.get('name')} registered successfully")
                    
                    # Verify user data
                    if (user.get('email') == test_user['email'] and 
                        user.get('name') == test_user['name'] and
                        user.get('college') == test_user['college']):
                        self.log_test("User Data Integrity", True, "All user data saved correctly")
                    else:
                        self.log_test("User Data Integrity", False, "User data mismatch")
                else:
                    self.log_test("User Registration Success", False, "Registration failed", data)
            else:
                self.log_test("User Registration Success", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("User Registration Success", False, f"Connection error: {str(e)}")
        
        # Test duplicate email registration
        try:
            response = requests.post(f"{self.base_url}/users/register", 
                                   json=test_user, 
                                   headers={'Content-Type': 'application/json'},
                                   timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if not data.get('success') and 'already exists' in data.get('message', '').lower():
                    self.log_test("Duplicate Email Prevention", True, "Correctly prevented duplicate registration")
                else:
                    self.log_test("Duplicate Email Prevention", False, "Should have prevented duplicate email", data)
            else:
                self.log_test("Duplicate Email Prevention", False, f"HTTP {response.status_code}")
        except Exception as e:
            self.log_test("Duplicate Email Prevention", False, f"Connection error: {str(e)}")
        
        # Test invalid email format
        invalid_user = test_user.copy()
        invalid_user['email'] = 'invalid-email-format'
        try:
            response = requests.post(f"{self.base_url}/users/register", 
                                   json=invalid_user, 
                                   headers={'Content-Type': 'application/json'},
                                   timeout=10)
            
            if response.status_code == 422:  # Validation error
                self.log_test("Invalid Email Validation", True, "Correctly rejected invalid email format")
            else:
                self.log_test("Invalid Email Validation", False, f"Expected 422, got {response.status_code}")
        except Exception as e:
            self.log_test("Invalid Email Validation", False, f"Connection error: {str(e)}")
    
    def test_user_retrieval(self):
        """Test user retrieval endpoints"""
        print("\n=== Testing User Retrieval ===")
        
        # Test get all users
        try:
            response = requests.get(f"{self.base_url}/users", timeout=10)
            if response.status_code == 200:
                users = response.json()
                if isinstance(users, list) and len(users) > 0:
                    self.log_test("Get All Users", True, f"Retrieved {len(users)} users")
                    
                    # Check if our created user is in the list
                    if self.created_user_email:
                        user_emails = [u.get('email') for u in users]
                        if self.created_user_email in user_emails:
                            self.log_test("Created User in List", True, "Newly created user found in users list")
                        else:
                            self.log_test("Created User in List", False, "Newly created user not found in list")
                else:
                    self.log_test("Get All Users", False, f"Expected list with users, got {type(users)} with {len(users) if isinstance(users, list) else 'N/A'} items")
            else:
                self.log_test("Get All Users", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Get All Users", False, f"Connection error: {str(e)}")
        
        # Test get specific user by ID
        if self.created_user_id:
            try:
                response = requests.get(f"{self.base_url}/users/{self.created_user_id}", timeout=10)
                if response.status_code == 200:
                    user = response.json()
                    if user.get('id') == self.created_user_id:
                        self.log_test("Get User by ID", True, f"Retrieved user {user.get('name')}")
                    else:
                        self.log_test("Get User by ID", False, "User ID mismatch")
                elif response.status_code == 404:
                    self.log_test("Get User by ID", False, "User not found")
                else:
                    self.log_test("Get User by ID", False, f"HTTP {response.status_code}")
            except Exception as e:
                self.log_test("Get User by ID", False, f"Connection error: {str(e)}")
        
        # Test get non-existent user
        fake_id = str(uuid.uuid4())
        try:
            response = requests.get(f"{self.base_url}/users/{fake_id}", timeout=10)
            if response.status_code == 404:
                self.log_test("Get Non-existent User", True, "Correctly returned 404 for invalid user ID")
            else:
                self.log_test("Get Non-existent User", False, f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("Get Non-existent User", False, f"Connection error: {str(e)}")
    
    def test_analytics_endpoints(self):
        """Test analytics and tracking endpoints"""
        print("\n=== Testing Analytics Endpoints ===")
        
        # Test page view tracking
        page_view_data = {
            "eventType": "page_view",
            "page": "/modules",
            "userId": self.created_user_id if self.created_user_id else str(uuid.uuid4()),
            "metadata": {"source": "test_suite", "browser": "test_browser"}
        }
        
        try:
            response = requests.post(f"{self.base_url}/analytics/page-view", 
                                   json=page_view_data,
                                   headers={'Content-Type': 'application/json'},
                                   timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    self.log_test("Page View Tracking", True, "Page view tracked successfully")
                else:
                    self.log_test("Page View Tracking", False, "Tracking failed", data)
            else:
                self.log_test("Page View Tracking", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Page View Tracking", False, f"Connection error: {str(e)}")
        
        # Test module engagement tracking
        if self.created_user_id:
            module_tracking_data = {
                "userId": self.created_user_id,
                "moduleId": 1,  # Add the required moduleId field
                "action": "view"
            }
            
            try:
                response = requests.post(f"{self.base_url}/modules/1/track", 
                                       json=module_tracking_data,
                                       headers={'Content-Type': 'application/json'},
                                       timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get('success'):
                        self.log_test("Module Engagement Tracking", True, "Module engagement tracked successfully")
                    else:
                        self.log_test("Module Engagement Tracking", False, "Tracking failed", data)
                else:
                    self.log_test("Module Engagement Tracking", False, f"HTTP {response.status_code}", response.text)
            except Exception as e:
                self.log_test("Module Engagement Tracking", False, f"Connection error: {str(e)}")
        
        # Test platform statistics
        try:
            response = requests.get(f"{self.base_url}/analytics/stats", timeout=10)
            if response.status_code == 200:
                stats = response.json()
                required_fields = ['totalUsers', 'totalRegistrations', 'moduleViews', 'recentActivity', 'popularModules']
                if all(field in stats for field in required_fields):
                    self.log_test("Platform Statistics", True, f"Stats retrieved: {stats.get('totalUsers', 0)} users, {stats.get('totalRegistrations', 0)} registrations")
                else:
                    missing = [f for f in required_fields if f not in stats]
                    self.log_test("Platform Statistics", False, f"Missing fields: {missing}")
            else:
                self.log_test("Platform Statistics", False, f"HTTP {response.status_code}", response.text)
        except Exception as e:
            self.log_test("Platform Statistics", False, f"Connection error: {str(e)}")
    
    def run_all_tests(self):
        """Run all test suites"""
        print(f"🚀 Starting Chakra8 Backend API Tests")
        print(f"📍 Testing against: {self.base_url}")
        print("=" * 60)
        
        # Run test suites in order
        self.test_health_endpoints()
        self.test_modules_endpoints()
        self.test_user_registration()
        self.test_user_retrieval()
        self.test_analytics_endpoints()
        
        # Generate summary
        self.generate_summary()
    
    def generate_summary(self):
        """Generate test summary"""
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['success'])
        failed_tests = total_tests - passed_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print(f"\n🔍 FAILED TESTS:")
            for result in self.test_results:
                if not result['success']:
                    print(f"   • {result['test']}: {result['message']}")
        
        print("\n" + "=" * 60)
        
        # Return summary for programmatic use
        return {
            'total': total_tests,
            'passed': passed_tests,
            'failed': failed_tests,
            'success_rate': (passed_tests/total_tests)*100,
            'results': self.test_results
        }

if __name__ == "__main__":
    tester = Chakra8APITester()
    tester.run_all_tests()
    
    # Generate final summary
    total_tests = len(tester.test_results)
    passed_tests = sum(1 for result in tester.test_results if result['success'])
    failed_tests = total_tests - passed_tests
    
    # Exit with appropriate code
    exit(0 if failed_tests == 0 else 1)