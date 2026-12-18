from dataclasses import dataclass, FrozenInstanceError
from datetime import date


class Learner:
    def __init__(self, learner_id, name):
        if not self.is_valid_id(learner_id):
            raise ValueError("Invalid learner ID")
        self.__learner_id = learner_id.strip().upper()
        self.name = " ".join(name.split()).title()

    @property
    def learner_id(self):
        return self.__learner_id

    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)

    def __repr__(self):
        return f"Learner({self.learner_id!r}, {self.name!r})"

    def __str__(self):
        return f"{self.learner_id} - {self.name}"

    @staticmethod
    def is_valid_id(value):
        value = value.strip().upper()
        return len(value) == 4 and value[0] == "L" and value[1:].isdigit()

    @classmethod
    def from_dict(cls, data):
        return cls(data["learner_id"], data["name"])


class Course:
    def __init__(self, code, title):
        self.__course_code = code.strip().upper()
        self.title = title.strip()

    @property
    def course_code(self):
        return self.__course_code

    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_code == other.course_code

    def __hash__(self):
        return hash(self.course_code)

    def __repr__(self):
        return f"Course({self.course_code!r}, {self.title!r})"


@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    date: str
    status: str
    course_code: str = "PY101"

    def __post_init__(self):
        if not Learner.is_valid_id(self.learner_id):
            raise ValueError("Invalid learner ID")
        status = self.status.strip().upper()
        if status not in ("P", "A"):
            raise ValueError("Status must be P or A")
        try:
            parsed = date.fromisoformat(self.date)
            if parsed.isoformat() != self.date:
                raise ValueError
        except ValueError:
            raise ValueError("Date must be YYYY-MM-DD") from None
        object.__setattr__(self, "status", status)
        learner_id = self.learner_id.strip().upper()
        course_code = self.course_code.strip().upper()
        object.__setattr__(self, "learner_id", learner_id)
        object.__setattr__(self, "course_code", course_code)


def parse_attendance_line(line):
    learner_id, separator, detail = line.strip().partition("/")
    if not separator:
        raise ValueError("Missing '/' separator")
    if not Learner.is_valid_id(learner_id):
        raise ValueError("Invalid learner ID")
    if len(detail) <= 11:
        raise ValueError("Line is too short for name, date and status")
    if not detail[:-11].strip():
        raise ValueError("Learner name is missing")
    return AttendanceRecord(learner_id, detail[-11:-1], detail[-1])


def create_report(course, records, learners):
    title = f"ATTENDANCE REPORT - {course.title}".center(62)
    header = ("Learner ID".ljust(13) + "Name".ljust(23)
              + "Date".rjust(14) + "Status".rjust(12))
    rule = "-" * 62
    rows = [title, rule, header, rule]
    for r in records:
        learner = learners.get(r.learner_id)
        name = learner.name if learner else "Unknown"
        rows.append(f"{r.learner_id:<13}{name:<23}"
                    f"{r.date:>14}{r.status:>12}")
    present = sum(r.status == "P" for r in records)
    percent = present / len(records) * 100 if records else 0
    rows.extend([rule, f"Attendance percentage: {percent:>6.2f}%"])
    return "\n".join(rows)


def main():
    a = Learner.from_dict({"learner_id": "l101", "name": "Asha"})
    b = Learner("L102", "Ravi Das")
    course = Course("py101", "Python Foundations")
    learners = {a.learner_id: a, b.learner_id: b}
    learner_map = {a: "Asha dictionary value", b: "Ravi dictionary value"}
    course_map = {course: "Python course dictionary value"}
    print("SET 3 - ATTENDANCE REPORT GENERATOR")
    print(learner_map[Learner("L101", "Other Name")])
    print(course_map[Course("PY101", "Other title")])

    source = [
        "L101/Asha2024-03-01P", "L102/Ravi Das2024-03-01P",
        "L10X/Bad2024-03-01P", "L103/NoDateP",
        "L102/Ravi Das2024-03-01A"
    ]
    records = []
    print("\nLINE VALIDATION")
    for line in source:
        try:
            r = parse_attendance_line(line)
            records.append(r)
            print(f"VALID   {line} -> {r.status}")
        except ValueError as error:
            print(f"INVALID {line} -> {error}")
    print("\n" + create_report(course, records, learners))

    print("\nFROZEN RECORD")
    try:
        records[0].status = "A"
    except FrozenInstanceError as error:
        print(f"Modification rejected: {type(error).__name__}")


if __name__ == "__main__":
    main()
