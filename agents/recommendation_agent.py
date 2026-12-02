def get_recommendation(root_cause):

    if root_cause == "Possible SSD media degradation":
        return [
            "Run SMART diagnostics",
            "Backup critical data",
            "Schedule disk replacement"
        ]

    return ["No action required"]