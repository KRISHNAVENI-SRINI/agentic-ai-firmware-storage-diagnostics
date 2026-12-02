def count_severity(events):

    result = {
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for event in events:

        severity = event["severity"]

        if severity in result:
            result[severity] += 1

    return result
