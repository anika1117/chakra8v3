#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for Chakra8 - The 8-Module Student Chakravyuha
Tests all backend endpoints and verifies the 8 modules data integrity.
"""

import requests
import sys
import json
from datetime import datetime
from typing import Dict, List

class Chakra8APITester:
    def __init__(self, base_url="http://localhost:8001"):
        self.base_url = base_url
        self.api_base = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []
        
        # Expected 8 modules data for verification
        self.expected_modules = [
            {"id": 1, "title": "FriendFinder", "subtitle": "The Gateway", "icon": "users"},
            {"id": 2, "title": "CodeTracker", "subtitle": "The Skill Monitor", "icon": "code"},
            {"id": 3, "title": "LearnSwap", "subtitle": "The Knowledge Trade", "icon": "repeat"},
            {"id": 4, "title": "MoodTunes+", "subtitle": "The Mind Healer", "icon": "heart"},
            {"id": 5, "title": "SmartSplit", "subtitle": "The Treasurer", "icon": "calculator"},
            {"id": 6, "title": "CodePractice", "subtitle": "The Training Ground", "icon": "target"},
            {"id": 7, "title": "BrainPuzzles", "subtitle": "The Mind Sharpening Arena", "icon": "puzzle"},
            {"id": 8, "title": "SmartResume", "subtitle": "The Victory Flag", "icon": "flag"}
        ]

    def log_test(self, name: str, success: bool, details: str = ""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}")
        else:
            print(f"❌ {name} - {details}")
        
        self.test_results.append({
            "name": name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        })

    def run_test(self, name: str, method: str, endpoint: str, expected_status: int = 200, 
                 data: Dict = None, headers: Dict = None) -> tuple:
        """Run a single API test"""
        url = f"{self.api_base}/{endpoint}" if not endpoint.startswith('http') else endpoint
        
        if headers is None:
            headers = {'Content-Type': 'application/json'}
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=10)
            else:
                raise ValueError(f"Unsupported method: {method}")

            success = response.status_code == expected_status
            response_data = {}
            
            try:
                response_data = response.json()
            except:
                response_data = {"raw_response": response.text}

            details = f"Status: {response.status_code}"
            if not success:
                details += f" (expected {expected_status})"
                if response_data.get('detail'):
                    details += f" - {response_data['detail']}"

            self.log_test(name, success, details)
            return success, response_data, response.status_code

        except requests.exceptions.RequestException as e:
            self.log_test(name, False, f"Request failed: {str(e)}")
            return False, {}, 0
        except Exception as e:
            self.log_test(name, False, f"Unexpected error: {str(e)}")
            return False, {}, 0

    def test_health_endpoints(self):
        """Test health check endpoints"""
        print("\n🔍 Testing Health Endpoints...")
        
        # Test root endpoint
        self.run_test("Root Endpoint", "GET", "")
        
        # Test health check endpoint
        success, data, status = self.run_test("Health Check", "GET", "health")
        
        if success and data:
            if data.get('status') == 'healthy' and data.get('database') == 'connected':
                self.log_test("Database Connection", True, "Database is connected")
            else:
                self.log_test("Database Connection", False, f"Database status: {data.get('database', 'unknown')}")

    def test_modules_endpoints(self):
        """Test module-related endpoints"""
        print("\n🔍 Testing Module Endpoints...")
        
        # Test get all modules
        success, modules_data, status = self.run_test("Get All Modules", "GET", "modules")
        
        if success and modules_data:
            # Verify we have exactly 8 modules
            if len(modules_data) == 8:
                self.log_test("Module Count Verification", True, "Found exactly 8 modules")
            else:
                self.log_test("Module Count Verification", False, f"Expected 8 modules, found {len(modules_data)}")
            
            # Verify each expected module exists
            found_modules = {module['id']: module for module in modules_data}
            
            for expected in self.expected_modules:
                module_id = expected['id']
                if module_id in found_modules:
                    module = found_modules[module_id]
                    
                    # Check required fields
                    required_fields = ['id', 'title', 'subtitle', 'icon', 'description', 'color', 'features']
                    missing_fields = [field for field in required_fields if field not in module]
                    
                    if not missing_fields:
                        # Verify specific module data
                        if (module['title'] == expected['title'] and 
                            module['subtitle'] == expected['subtitle'] and 
                            module['icon'] == expected['icon']):
                            self.log_test(f"Module {module_id} ({expected['title']})", True, "All fields correct")
                        else:
                            self.log_test(f"Module {module_id} ({expected['title']})", False, "Field mismatch")
                    else:
                        self.log_test(f"Module {module_id} Fields", False, f"Missing fields: {missing_fields}")
                else:
                    self.log_test(f"Module {module_id} ({expected['title']})", False, "Module not found")
            
            # Test individual module endpoints
            for module_id in [1, 3, 8]:  # Test a few specific modules
                self.run_test(f"Get Module {module_id}", "GET", f"modules/{module_id}")
        
        # Test non-existent module
        self.run_test("Get Non-existent Module", "GET", "modules/999", expected_status=404)

    def test_user_endpoints(self):
        """Test user management endpoints"""
        print("\n🔍 Testing User Endpoints...")
        
        # Test get all users (should work even if empty)
        self.run_test("Get All Users", "GET", "users")
        
        # Test user registration
        test_user_data = {
            "name": f"Test User {datetime.now().strftime('%H%M%S')}",
            "email": f"test_{datetime.now().strftime('%H%M%S')}@chakra8.test",
            "college": "Test University",
            "year": "3rd Year"
        }
        
        success, user_response, status = self.run_test(
            "User Registration", 
            "POST", 
            "users/register", 
            expected_status=200,
            data=test_user_data
        )
        
        if success and user_response.get('success'):
            user_id = user_response.get('user', {}).get('id')
            if user_id:
                # Test get specific user
                self.run_test(f"Get User {user_id}", "GET", f"users/{user_id}")
            else:
                self.log_test("User ID Extraction", False, "No user ID in response")
        
        # Test duplicate registration
        self.run_test(
            "Duplicate Registration", 
            "POST", 
            "users/register", 
            expected_status=200,  # API returns 200 with success=false
            data=test_user_data
        )
        
        # Test invalid user data
        invalid_user_data = {
            "name": "",  # Invalid: empty name
            "email": "invalid-email",  # Invalid: bad email format
            "college": "",  # Invalid: empty college
            "year": "3rd Year"
        }
        
        self.run_test(
            "Invalid User Data", 
            "POST", 
            "users/register", 
            expected_status=422,  # Validation error
            data=invalid_user_data
        )

    def test_analytics_endpoints(self):
        """Test analytics and tracking endpoints"""
        print("\n🔍 Testing Analytics Endpoints...")
        
        # Test page view tracking
        page_view_data = {
            "eventType": "page_view",
            "page": "home",
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "test": True
            }
        }
        
        self.run_test(
            "Track Page View", 
            "POST", 
            "analytics/page-view", 
            data=page_view_data
        )
        
        # Test module engagement tracking
        engagement_data = {
            "userId": "test-user-id",
            "moduleId": 1,
            "action": "click"
        }
        
        self.run_test(
            "Track Module Engagement", 
            "POST", 
            "modules/1/track", 
            data=engagement_data
        )
        
        # Test platform stats
        self.run_test("Get Platform Stats", "GET", "analytics/stats")

    def test_cors_headers(self):
        """Test CORS configuration"""
        print("\n🔍 Testing CORS Headers...")
        
        try:
            # Make an OPTIONS request to check CORS
            response = requests.options(f"{self.api_base}/modules", timeout=10)
            
            cors_headers = {
                'Access-Control-Allow-Origin': response.headers.get('Access-Control-Allow-Origin'),
                'Access-Control-Allow-Methods': response.headers.get('Access-Control-Allow-Methods'),
                'Access-Control-Allow-Headers': response.headers.get('Access-Control-Allow-Headers'),
            }
            
            if cors_headers['Access-Control-Allow-Origin']:
                self.log_test("CORS Headers Present", True, "CORS headers found")
            else:
                self.log_test("CORS Headers Present", False, "No CORS headers found")
                
        except Exception as e:
            self.log_test("CORS Test", False, f"CORS test failed: {str(e)}")

    def run_all_tests(self):
        """Run all test suites"""
        print("🚀 Starting Chakra8 Backend API Tests...")
        print(f"Testing against: {self.base_url}")
        print("=" * 60)
        
        # Run all test suites
        self.test_health_endpoints()
        self.test_modules_endpoints()
        self.test_user_endpoints()
        self.test_analytics_endpoints()
        self.test_cors_headers()
        
        # Print summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.tests_run}")
        print(f"Passed: {self.tests_passed}")
        print(f"Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run*100):.1f}%")
        
        # Show failed tests
        failed_tests = [test for test in self.test_results if not test['success']]
        if failed_tests:
            print(f"\n❌ Failed Tests ({len(failed_tests)}):")
            for test in failed_tests:
                print(f"  • {test['name']}: {test['details']}")
        
        return self.tests_passed == self.tests_run

def main():
    """Main test execution"""
    # Use the public endpoint from frontend .env
    backend_url = "http://localhost:8001"  # This should match REACT_APP_BACKEND_URL
    
    tester = Chakra8APITester(backend_url)
    
    try:
        success = tester.run_all_tests()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n\n⚠️ Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n\n💥 Test execution failed: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())