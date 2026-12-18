class AuditLog:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "w", encoding="utf-8")
        print("Audit file opened")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        print("Audit file closed")
        return False
