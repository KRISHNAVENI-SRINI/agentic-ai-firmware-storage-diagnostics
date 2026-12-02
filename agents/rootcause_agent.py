def find_root_cause(classified_issues):

    if any(category == "Disk Failure" for category, _ in classified_issues):
        return "Possible SSD media degradation"

    if any(category == "Disk Health" for category, _ in classified_issues):
        return "Disk health threshold exceeded"

    if any(category == "Hardware Warning" for category, _ in classified_issues):
        return "Temperature threshold exceeded"

    return "No critical issue detected"