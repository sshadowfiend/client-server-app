from sqlalchemy import Column, ForeignKey, Table, Uuid

from backend.core.infrastructure.database import BaseModel

subject_student = Table(
    "subject_student",
    BaseModel.metadata,
Column(
        "student_id",
        Uuid(as_uuid=True),
        ForeignKey("students.id"),
        primary_key=True
    ),
    Column(
        "subject_id",
        Uuid(as_uuid=True),
        ForeignKey("subjects.id"),
        primary_key=True
    )
)

subject_group = Table(
    "subject_group",
    BaseModel.metadata,
    Column(
        "group_id",
        Uuid(as_uuid=True),
        ForeignKey("groups.id"),
        primary_key=True
    ),
    Column(
        "subject_id",
        Uuid(as_uuid=True),
        ForeignKey("subjects.id"),
        primary_key=True
    )
)
