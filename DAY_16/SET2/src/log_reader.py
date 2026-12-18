def read_logs(filename):
    with open(filename, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                timestamp, level, service, duration = (
                    line.strip().split(",")
                )
                record = {
                    "timestamp": timestamp,
                    "level": level,
                    "service": service,
                    "response_time": int(duration)
                }
                if record["response_time"] < 0:
                    raise ValueError("Negative response time")
            except ValueError as e:
                print(f"Invalid log at line {number}: {e}")
            else:
                yield record
