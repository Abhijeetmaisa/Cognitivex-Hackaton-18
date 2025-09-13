#!/usr/bin/env python3
"""
System test script for Personal Finance Chatbot
"""
import requests
import json
import time

def test_backend_health():
    """Test if backend is running and healthy"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print("✅ Backend health check passed")
            print(f"   Status: {data.get('status')}")
            print(f"   Model loaded: {data.get('model_loaded')}")
            print(f"   Device: {data.get('device')}")
            return True
        else:
            print(f"❌ Backend health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend not responding: {e}")
        return False

def test_basic_chat():
    """Test basic chat functionality"""
    try:
        payload = {
            "message": "How can I save money as a student?",
            "persona": "student"
        }
        response = requests.post(
            "http://localhost:8000/chat", 
            json=payload, 
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and len(data.get('response', '')) > 50:
                print("✅ Basic chat test passed")
                print(f"   Response length: {len(data.get('response', ''))} characters")
                return True
            else:
                print("❌ Basic chat test failed: Invalid response")
                print(f"   Response: {data.get('response', 'No response')[:100]}...")
                return False
        else:
            print(f"❌ Basic chat test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Basic chat test error: {e}")
        return False

def test_budget_analysis():
    """Test budget analysis functionality"""
    try:
        payload = {
            "income": 3000,
            "expenses": {
                "rent": 1200,
                "food": 400,
                "transportation": 200,
                "entertainment": 150,
                "utilities": 100,
                "other": 200
            },
            "savings_goal": 500,
            "persona": "student"
        }
        response = requests.post(
            "http://localhost:8000/budget-analysis", 
            json=payload, 
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and len(data.get('response', '')) > 100:
                print("✅ Budget analysis test passed")
                return True
            else:
                print("❌ Budget analysis test failed: Invalid response")
                return False
        else:
            print(f"❌ Budget analysis test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Budget analysis test error: {e}")
        return False

def test_frontend():
    """Test if frontend is accessible"""
    try:
        response = requests.get("http://localhost:3000", timeout=10)
        if response.status_code == 200:
            print("✅ Frontend accessibility test passed")
            return True
        else:
            print(f"❌ Frontend test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Frontend not responding: {e}")
        return False

def main():
    print("🧪 Running Personal Finance Chatbot System Tests")
    print("=" * 60)
    
    tests = [
        ("Backend Health", test_backend_health),
        ("Basic Chat", test_basic_chat),
        ("Budget Analysis", test_budget_analysis),
        ("Frontend Access", test_frontend),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testing {test_name}...")
        if test_func():
            passed += 1
        time.sleep(1)  # Brief pause between tests
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your Personal Finance Chatbot is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the error messages above.")
        print("\n💡 Troubleshooting tips:")
        print("   1. Make sure both backend (port 8000) and frontend (port 3000) are running")
        print("   2. Wait for the AI model to fully load (can take 5-10 minutes)")
        print("   3. Check the console logs for detailed error messages")
    
    return passed == total

if __name__ == "__main__":
    main()
