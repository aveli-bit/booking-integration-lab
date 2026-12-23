def success_rate(rows):
    planned = len(rows)
    if not planned:
        return None
    measured = [row for row in rows if row["status"] != "blocked"]
    passed = sum(row["status"] == "passed" for row in measured)
    return passed / planned
