"""
Test script for llama service
"""
import sys
sys.path.insert(0, '/Users/iqrasubhanmulla/global-ai-pathways-2/backend')

from app.services.llama_service import get_recommendation

# Sample student data
student_data = """
Name: John Doe
Location: India
GPA: 3.8/4.0
Interests: Artificial Intelligence, Data Science, Machine Learning
Languages: English, Hindi
Work Experience: 2 years as a junior developer
Target Skills: Python, TensorFlow, Cloud Computing
Budget: $30,000 - $50,000 per year
"""

print("=" * 60)
print("Testing Llama Service with Student Data")
print("=" * 60)
print("\nStudent Profile:")
print(student_data)
print("\n" + "=" * 60)
print("Generating recommendations from Llama AI...")
print("=" * 60 + "\n")

try:
    recommendation = get_recommendation(student_data)
    print("✅ SUCCESS! Llama Service Response:\n")
    print(recommendation)
    print("\n" + "=" * 60)
    print("✅ Llama Service is working correctly!")
    print("=" * 60)
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    print("\nMake sure Ollama is running on http://localhost:11434")
    sys.exit(1)
