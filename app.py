from agents.parser_agent import parse_logs
from agents.classifier_agent import classify_issues
from agents.rootcause_agent import find_root_cause
from agents.recommendation_agent import get_recommendation
from agents.rag_agent import search_knowledge_base
from db.db_service import get_all_diagnostics

from db.db_service import create_database
from db.db_service import save_root_cause

create_database()

log_file = input("Enter log file path: ")

issues = parse_logs(log_file)

classified_issues = classify_issues(issues)

root_cause = find_root_cause(classified_issues)

save_root_cause(root_cause)

recommendations = get_recommendation(root_cause)

print("\nDetected Issues:\n")

for category, issue in classified_issues:
    print(f"[{category}] -> {issue}")

print("\nRoot Cause:")
print(root_cause)

print("\nKnowledge Base:")

for _, issue in classified_issues:
    print(search_knowledge_base(issue))

print("\nRecommendations:")

for rec in recommendations:
    print(f"- {rec}")

print("\nDiagnostic History:")

history = get_all_diagnostics()

for row in history:
    print(row)