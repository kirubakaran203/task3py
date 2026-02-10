def dataset_summary_generator(data):
    summary = {
        "rows": len(data),
        "unique_values": {}
    }

    if not data:
        return summary

    for key in data[0]:
        unique_set = set()
        for row in data:
            unique_set.add(row[key])
        summary["unique_values"][key] = len(unique_set)

    return summary
