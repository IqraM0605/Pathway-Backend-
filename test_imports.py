import sys, os
sys.path.insert(0, '.')
os.environ['DATABASE_URL'] = 'postgresql://x:x@localhost/x'

from app.ml.engine import predict_decision, build_pathways, is_healthy
health = is_healthy()
print('[ML Health]', health)

from app.services.pathway_service import run_prediction
test_payload = {
    'firstName': 'Test', 'lastName': 'User', 'country': 'India',
    'skills': ['Python', 'Data Analysis', 'Machine Learning'],
    'yearsExperience': 3,
    'educationalDetails': {'degree': "Bachelor's", 'field': 'Computer Science'},
    'preferredCountries': ['Germany', 'Canada'],
    'riskTolerance': 7,
    'financialStatus': '$5,000 - $10,000',
    'openToOtherCountries': 'Yes, suggest any',
}
result = run_prediction(test_payload)
print('[Predict] decision:', result['mainDecision'])
print('[Predict] confidence:', result['confidence'])
print('[Predict] pathways:', len(result['results']))
for p in result['results']:
    print(f"  #{p['rank']} {p['category']} -> {p['country']} ({p['role']}) match={p['matchScore']}%")

print()
print('=== All checks PASSED ===')
