from app.services.llama_service import get_recommendation

student = {
    "preferredCareer": "Cyber Security Engineer",
    "loanCapacity": "15 Lakhs",
    "financialGoals": "High Salary"
}

print(get_recommendation(student))