#!/usr/bin/env python3
"""
Interactive Llama Service Tester
==================================
Ask questions to the llama service and get responses.
"""

from app.services.llama_service import get_recommendation
import json


def test_interactive():
    print("=" * 70)
    print("  🤖 LLAMA SERVICE INTERACTIVE TEST")
    print("=" * 70)
    print("\nYou can test different student profiles and get recommendations.")
    print("Type 'exit' to quit.\n")

    while True:
        print("\n" + "-" * 70)
        
        # Menu
        print("\nChoose an option:")
        print("1. Test with predefined student profile")
        print("2. Test with custom student profile")
        print("3. Ask a general question to Llama")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "4" or choice.lower() == "exit":
            print("\n✅ Goodbye!")
            break
        
        # Option 1: Predefined profiles
        elif choice == "1":
            print("\nPredefined Profiles:")
            print("A. High-achieving STEM student")
            print("B. Business-oriented student")
            print("C. Creative student with tech interest")
            
            profile_choice = input("Choose profile (A/B/C): ").strip().upper()
            
            profiles = {
                "A": {
                    "name": "Alex Chen",
                    "age": 18,
                    "strengths": ["Mathematics", "Physics", "Programming"],
                    "interests": ["AI/ML", "Quantum Computing", "Research"],
                    "grades": "GPA 3.9/4.0",
                    "extracurricular": ["Science Olympiad", "Coding Club Lead"],
                    "language": "English, Mandarin, Python, C++"
                },
                "B": {
                    "name": "Jordan Smith",
                    "age": 19,
                    "strengths": ["Business", "Communication", "Leadership"],
                    "interests": ["Entrepreneurship", "Finance", "International Business"],
                    "grades": "GPA 3.7/4.0",
                    "extracurricular": ["Business Club", "Debate Team"],
                    "language": "English, Spanish"
                },
                "C": {
                    "name": "Maya Patel",
                    "age": 17,
                    "strengths": ["Design", "Problem-solving", "Technology"],
                    "interests": ["Web Development", "UX/UI Design", "Digital Art"],
                    "grades": "GPA 3.6/4.0",
                    "extracurricular": ["Design Club", "Hackathons", "Content Creation"],
                    "language": "English, Hindi, JavaScript, React"
                }
            }
            
            if profile_choice in profiles:
                student_data = json.dumps(profiles[profile_choice], indent=2)
                print(f"\n📋 Testing with profile:\n{student_data}")
                
                print("\n⏳ Llama is thinking...")
                response = get_recommendation(student_data)
                
                print("\n" + "=" * 70)
                print("🎯 LLAMA RECOMMENDATION:")
                print("=" * 70)
                print(response)
                print("=" * 70)
            else:
                print("❌ Invalid choice!")
        
        # Option 2: Custom profile
        elif choice == "2":
            print("\n📝 Enter custom student profile details:")
            name = input("Name: ").strip()
            age = input("Age: ").strip()
            strengths = input("Strengths (comma-separated): ").strip()
            interests = input("Interests (comma-separated): ").strip()
            grades = input("Grades/GPA: ").strip()
            languages = input("Languages/Skills (comma-separated): ").strip()
            
            student_data = json.dumps({
                "name": name,
                "age": age,
                "strengths": [s.strip() for s in strengths.split(",")],
                "interests": [i.strip() for i in interests.split(",")],
                "grades": grades,
                "languages": [l.strip() for l in languages.split(",")]
            }, indent=2)
            
            print(f"\n📋 Profile:\n{student_data}")
            print("\n⏳ Llama is thinking...")
            response = get_recommendation(student_data)
            
            print("\n" + "=" * 70)
            print("🎯 LLAMA RECOMMENDATION:")
            print("=" * 70)
            print(response)
            print("=" * 70)
        
        # Option 3: General question
        elif choice == "3":
            question = input("\n❓ Ask Llama a question: ").strip()
            
            if question:
                print("\n⏳ Llama is thinking...")
                response = get_recommendation(question)
                
                print("\n" + "=" * 70)
                print("💬 LLAMA RESPONSE:")
                print("=" * 70)
                print(response)
                print("=" * 70)
        
        else:
            print("❌ Invalid choice! Please enter 1-4.")


if __name__ == "__main__":
    test_interactive()
