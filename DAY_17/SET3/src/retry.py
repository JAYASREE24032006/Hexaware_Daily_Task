from time import sleep


class DatabaseConnectionError(Exception):
    pass


def retry(operation, errors, label, attempts=3):
    if attempts < 1:
        raise ValueError("At least one attempt is required")
    for attempt in range(1, attempts + 1):
        try:
            return operation()
        except errors as e:
            if attempt == attempts:
                raise DatabaseConnectionError(
                    f"{label} failed after {attempts} attempts"
                ) from e
            print(f"{label}: retry {attempt}/{attempts - 1}")
            sleep(0.2 * attempt)
