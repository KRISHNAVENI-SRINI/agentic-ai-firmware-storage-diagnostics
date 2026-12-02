def parse_logs(file_path):
    with open(file_path, "r") as file:
        logs = file.readlines()

    issues = []

    for log in logs:
        if "WARN" in log or "ERROR" in log:
            issues.append(log.strip())

    return issues