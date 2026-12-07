from dataclasses import dataclass


@dataclass
class Student:
    first_name: str
    last_name: str
    address: str
    nic: str
    nationality: str
    academic_year: str
    student_id: str
    def get_gender(self):
        pass

