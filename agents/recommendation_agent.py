def get_recommendation(root_cause):

    if root_cause == "Possible SSD media degradation":
        return [
            "Run SMART diagnostics",
            "Backup critical data",
            "Schedule disk replacement"
        ]

    if root_cause == "Disk health threshold exceeded":
        return [
            "Run SMART diagnostics",
            "Monitor disk health",
            "Schedule preventive maintenance"
        ]

    if root_cause == "Temperature threshold exceeded":
        return [
            "Check cooling system",
            "Verify airflow",
            "Monitor device temperature"
        ]

    return ["No action required"]