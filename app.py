from agents.parser_agent import parse_logs
from agents.classifier_agent import classify_issues
from agents.rootcause_agent import find_root_cause
from agents.recommendation_agent import get_recommendation

issues = parse_logs("data/firmware_logs.txt")

classified_issues = classify_issues(issues)

root_cause = find_root_cause(classified_issues)

recommendations = get_recommendation(root_cause)

print("\nDetected Issues:\n")

for category, issue in classified_issues:
    print(f"[{category}] -> {issue}")

print("\nRoot Cause:")
print(root_cause)

print("\nRecommendations:")
for rec in recommendations:
    print(f"- {rec}")