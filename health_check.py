import requests
import time
import sys
from typing import Dict, List
import json

class HealthChecker:
    def __init__(self):
        self.services = {
            "FastAPI Backend": "http://localhost:8000/api/health",
            "Streamlit Frontend": "http://localhost:8501/_stcore/health",
            "Next.js Frontend": "http://localhost:3000/api/health"
        }
        
    def check_service(self, name: str, url: str) -> Dict:
        """Check health of a single service"""
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return {
                    "service": name,
                    "status": "healthy",
                    "response_time": response.elapsed.total_seconds(),
                    "details": response.json() if response.headers.get('content-type', '').startswith('application/json') else "OK"
                }
            else:
                return {
                    "service": name,
                    "status": "unhealthy",
                    "error": f"HTTP {response.status_code}",
                    "response_time": response.elapsed.total_seconds()
                }
        except requests.exceptions.ConnectionError:
            return {
                "service": name,
                "status": "offline",
                "error": "Connection refused"
            }
        except requests.exceptions.Timeout:
            return {
                "service": name,
                "status": "timeout",
                "error": "Request timeout"
            }
        except Exception as e:
            return {
                "service": name,
                "status": "error",
                "error": str(e)
            }
    
    def check_all_services(self) -> List[Dict]:
        """Check health of all services"""
        results = []
        for name, url in self.services.items():
            result = self.check_service(name, url)
            results.append(result)
        return results
    
    def wait_for_services(self, timeout: int = 60) -> bool:
        """Wait for all services to become healthy"""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            results = self.check_all_services()
            healthy_count = sum(1 for r in results if r["status"] == "healthy")
            
            print(f"⏳ Waiting for services... ({healthy_count}/{len(results)} healthy)")
            
            if healthy_count == len(results):
                print("✅ All services are healthy!")
                return True
            
            time.sleep(5)
        
        print("⏰ Timeout waiting for services to become healthy")
        return False
    
    def print_status_report(self):
        """Print detailed status report"""
        results = self.check_all_services()
        
        print("\n🏥 Health Check Report")
        print("=" * 50)
        
        for result in results:
            status_emoji = {
                "healthy": "✅",
                "unhealthy": "⚠️",
                "offline": "❌",
                "timeout": "⏰",
                "error": "💥"
            }.get(result["status"], "❓")
            
            print(f"{status_emoji} {result['service']}: {result['status'].upper()}")
            
            if "response_time" in result:
                print(f"   Response time: {result['response_time']:.3f}s")
            
            if "error" in result:
                print(f"   Error: {result['error']}")
            
            if "details" in result and isinstance(result["details"], dict):
                if "model_loaded" in result["details"]:
                    model_status = "✅ Loaded" if result["details"]["model_loaded"] else "❌ Not loaded"
                    print(f"   AI Model: {model_status}")
                if "device" in result["details"]:
                    print(f"   Device: {result['details']['device']}")
            
            print()

def main():
    """Main health check function"""
    if len(sys.argv) > 1 and sys.argv[1] == "--wait":
        # Wait for services to start
        checker = HealthChecker()
        if checker.wait_for_services():
            checker.print_status_report()
        else:
            print("❌ Some services failed to start properly")
            sys.exit(1)
    else:
        # Just check current status
        checker = HealthChecker()
        checker.print_status_report()

if __name__ == "__main__":
    main()
