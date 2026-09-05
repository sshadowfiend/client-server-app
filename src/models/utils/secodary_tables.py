from sqlalchemy import Column, Table, ForeignKey, Uuid
from src.core.database import Base


subject_student = Table(
    "subject_student",
    Base.metadata,
    Column(
        "student_id",
        Uuid(as_uuid=True),
        ForeignKey("students.student_id"),
        primary_key=True
    ),
    Column(
        "subject_id",
        Uuid(as_uuid=True),
        ForeignKey("subjects.subject_id"),
        primary_key=True
    )
)

subject_group = Table(
    "subject_group",
    Base.metadata,
    Column(
        "group_id",
        Uuid(as_uuid=True),
        ForeignKey("groups.group_id"),
        primary_key=True
    ),
    Column(
        "subject_id",
        Uuid(as_uuid=True),
        ForeignKey("subjects.subject_id"),
        primary_key=True
    )
)

