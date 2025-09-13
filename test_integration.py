import requests
import json
import time
import sys
from typing import Dict, Any

class IntegrationTester:
    def __init__(self, base_url: str = "http://localhost:8000/api"):
        self.base_url = base_url
        self.test_results = []
    
    def test_health_endpoint(self) -> bool:
        """Test the health check endpoint"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=10)
            success = response.status_code == 200
            
            result = {
                "test": "Health Check",
                "success": success,
                "status_code": response.status_code,
                "response": response.json() if success else response.text
            }
            
            self.test_results.append(result)
            return success
        except Exception as e:
            self.test_results.append({
                "test": "Health Check",
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_basic_chat(self) -> bool:
        """Test basic chat functionality"""
        try:
            payload = {
                "message": "How can I save money on groceries?",
                "persona": "student"
            }
            
            response = requests.post(
                f"{self.base_url}/chat",
                json=payload,
                timeout=30
            )
            
            success = response.status_code == 200
            data = response.json() if success else {}
            
            result = {
                "test": "Basic Chat",
                "success": success and data.get("success", False),
                "status_code": response.status_code,
                "has_response": bool(data.get("response", "")),
                "persona": data.get("persona", "")
            }
            
            self.test_results.append(result)
            return result["success"]
        except Exception as e:
            self.test_results.append({
                "test": "Basic Chat",
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_enhanced_chat(self) -> bool:
        """Test enhanced chat with NLU"""
        try:
            payload = {
                "message": "I'm worried about my spending habits and need help",
                "persona": "professional"
            }
            
            response = requests.post(
                f"{self.base_url}/chat-enhanced",
                json=payload,
                timeout=30
            )
            
            success = response.status_code == 200
            data = response.json() if success else {}
            
            result = {
                "test": "Enhanced Chat with NLU",
                "success": success and data.get("success", False),
                "status_code": response.status_code,
                "has_nlu_analysis": "nlu_analysis" in data,
                "has_context": "context_used" in data
            }
            
            self.test_results.append(result)
            return result["success"]
        except Exception as e:
            self.test_results.append({
                "test": "Enhanced Chat with NLU",
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_nlu_analysis(self) -> bool:
        """Test NLU analysis endpoint"""
        try:
            payload = {
                "text": "I'm stressed about my credit card debt and worried about my financial future"
            }
            
            response = requests.post(
                f"{self.base_url}/nlu-analysis",
                json=payload,
                timeout=15
            )
            
            success = response.status_code == 200
            data = response.json() if success else {}
            
            result = {
                "test": "NLU Analysis",
                "success": success and data.get("success", False),
                "status_code": response.status_code,
                "has_sentiment": "sentiment" in data,
                "has_keywords": "keywords" in data,
                "has_emotions": "emotions" in data
            }
            
            self.test_results.append(result)
            return result["success"]
        except Exception as e:
            self.test_results.append({
                "test": "NLU Analysis",
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_budget_analysis(self) -> bool:
        """Test budget analysis functionality"""
        try:
            payload = {
                "income": 5000,
                "expenses": {
                    "rent": 1500,
                    "food": 600,
                    "transportation": 300,
                    "entertainment": 200,
                    "utilities": 150,
                    "other": 250
                },
                "savings_goal": 1000,
                "persona": "student"
            }
            
            response = requests.post(
                f"{self.base_url}/budget-analysis",
                json=payload,
                timeout=30
            )
            
            success = response.status_code == 200
            data = response.json() if success else {}
            
            result = {
                "test": "Budget Analysis",
                "success": success and data.get("success", False),
                "status_code": response.status_code,
                "has_response": bool(data.get("response", ""))
            }
            
            self.test_results.append(result)
            return result["success"]
        except Exception as e:
            self.test_results.append({
                "test": "Budget Analysis",
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_spending_insights(self) -> bool:
        """Test spending insights functionality"""
        try:
            payload = {
                "monthly_expenses": {
                    "housing": 1500,
                    "food": 600,
                    "transportation": 300,
                    "entertainment": 400,
                    "utilities": 150,
                    "healthcare": 200,
                    "shopping": 300,
                    "other": 250
                },
                "income": 5000,
                "goals": [
                    {
                        "name": "Emergency Fund",
                        "amount": 10000,
                        "deadline_months": 12
                    }
                ],
                "persona": "professional"
            }
            
            response = requests.post(
                f"{self.base_url}/spending-insights",
                json=payload,
                timeout=30
            )
            
            success = response.status_code == 200
            data = response.json() if success else {}
            
            result = {
                "test": "Spending Insights",
                "success": success and data.get("success", False),
                "status_code": response.status_code,
                "has_response": bool(data.get("response", ""))
            }
            
            self.test_results.append(result)
            return result["success"]
        except Exception as e:
            self.test_results.append({
                "test": "Spending Insights",
                "success": False,
                "error": str(e)
            })
            return False
    
    def run_all_tests(self) -> bool:
        """Run all integration tests"""
        print("🧪 Running Integration Tests")
        print("=" * 40)
        
        tests = [
            ("Health Check", self.test_health_endpoint),
            ("Basic Chat", self.test_basic_chat),
            ("Enhanced Chat", self.test_enhanced_chat),
            ("NLU Analysis", self.test_nlu_analysis),
            ("Budget Analysis", self.test_budget_analysis),
            ("Spending Insights", self.test_spending_insights)
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"\n🔍 Testing {test_name}...")
            
            try:
                success = test_func()
                if success:
                    print(f"✅ {test_name} passed")
                    passed += 1
                else:
                    print(f"❌ {test_name} failed")
            except Exception as e:
                print(f"💥 {test_name} crashed: {e}")
        
        print(f"\n📊 Test Results: {passed}/{total} passed")
        
        if passed == total:
            print("🎉 All tests passed!")
            return True
        else:
            print("⚠️  Some tests failed. Check the logs above.")
            return False
    
    def print_detailed_results(self):
        """Print detailed test results"""
        print("\n📋 Detailed Test Results")
        print("=" * 50)
        
        for result in self.test_results:
            status = "✅ PASS" if result["success"] else "❌ FAIL"
            print(f"{status} {result['test']}")
            
            for key, value in result.items():
                if key != "test" and key != "success":
                    print(f"   {key}: {value}")
            print()

def main():
    """Main testing function"""
    # Wait for services to be ready
    print("⏳ Waiting for services to start...")
    time.sleep(5)
    
    tester = IntegrationTester()
    
    if "--detailed" in sys.argv:
        success = tester.run_all_tests()
        tester.print_detailed_results()
    else:
        success = tester.run_all_tests()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
