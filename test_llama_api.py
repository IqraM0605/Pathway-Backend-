"""
Test script for llama service via FastAPI endpoint
"""
import requests
import json
import time

# FastAPI server URL
API_URL = "http://localhost:8000/pathways/predict"

# Sample student profile data matching the frontend schema
student_profile = {
    "firstName": "John",
    "lastName": "Doe",
    "email": "john.doe@example.com",
    "country": "India",
    "educationalDetails": {
        "currentLevel": "Bachelor's",
        "gpa": 3.8,
        "field": "Computer Science"
    },
    "skills": ["Python", "Machine Learning", "TensorFlow", "Data Analysis"],
    "currentStatus": "Working",
    "yearsExperience": 2,
    "currentRole": "Junior Developer",
    "preferredCountries": ["Canada", "USA", "UK"],
    "preferWorkOrStudy": "Study",
    "financialGoals": "High Earning Potential",
    "loanCapacity": "$50,000 USD",
    "financialStatus": "Middle Income",
    "timeAvailability": "2 years",
    "riskTolerance": 7,
    "workLifeBalance": 8,
    "lifestyle": ["Tech Hub", "Good Weather", "Cost Effective"],
    "preferredUniversities": ["Stanford", "MIT", "University of Toronto"],
    "preferredCareer": "AI/ML Engineer",
    "priorities": ["Career Growth", "Education Quality", "Work Visa Opportunities"],
    "openToOtherCountries": "Yes, suggest any"
}

print("=" * 70)
print("Testing Llama Service via FastAPI API Endpoint")
print("=" * 70)
print(f"\n📡 API URL: {API_URL}")
print(f"⏰ Sending request at: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
print("-" * 70)
print("Request Payload:")
print("-" * 70)
print(json.dumps(student_profile, indent=2))
print("\n" + "=" * 70)
print("Waiting for LLM response (this may take 10-30 seconds)...")
print("=" * 70 + "\n")

try:
    # Send POST request
    response = requests.post(API_URL, json=student_profile, timeout=120)
    
    if response.status_code == 200:
        result = response.json()
        
        print("✅ SUCCESS! API Response:\n")
        print(json.dumps(result, indent=2))
        
        print("\n" + "=" * 70)
        print("✅ Llama Service API Test PASSED!")
        print("=" * 70)
        
        # Extract and display the recommendation
        if "results" in result and result["results"]:
            recommendation = result["results"][0].get("summary", "No summary")
            print("\n📋 LLM Recommendation Summary:")
            print("-" * 70)
            print(recommendation)
            print("-" * 70)
    else:
        print(f"❌ ERROR: API returned status code {response.status_code}")
        print(f"Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("❌ ERROR: Could not connect to FastAPI server")
    print("   Make sure the server is running on http://localhost:8000")
    print("   Run: python3 run.py")
    
except requests.exceptions.Timeout:
    print("❌ ERROR: Request timeout")
    print("   The LLM is taking too long to respond")
    print("   Make sure Ollama is running and responsive")
    
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
