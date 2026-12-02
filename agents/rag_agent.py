def search_knowledge_base(issue):

    with open("docs/troubleshooting_guide.txt", "r") as file:
        content = file.read()

    if "Media Error" in issue:
        return "Possible SSD media degradation. Recommended action: Replace disk and backup data."

    if "SMART" in issue:
        return "Disk health has crossed safe limits. Recommended action: Run diagnostics."

    if "Temperature" in issue:
        return "Check cooling and airflow."

    return "No information found."