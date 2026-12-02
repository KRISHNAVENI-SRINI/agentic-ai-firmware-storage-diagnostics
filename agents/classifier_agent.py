def classify_issues(issues):
    classified = []

    for issue in issues:
        if "Temperature" in issue:
            classified.append(("Hardware Warning", issue))
        elif "SMART" in issue:
            classified.append(("Disk Health", issue))
        elif "Media Error" in issue:
            classified.append(("Disk Failure", issue))
        elif "Read Retry" in issue:
            classified.append(("I/O Error", issue))

    return classified