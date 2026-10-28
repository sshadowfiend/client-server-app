import uuid
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas import StudentCreate, StudentUpdate, StudentResponse, StudentEnroll
from src.repositories import StudentRepository, GroupRepository, DepartmentRepository


class StudentService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._student_repo = StudentRepository(db=db)
        self._group_repo = GroupRepository(db=db)
        self._department_repo = DepartmentRepository(db=db)

    async def enroll(self, payload: StudentEnroll) -> StudentResponse:

        department_id = await self._department_repo.get_id_by_name(payload.department_name)
        if department_id is None:
            raise ValueError(f"Department {payload.department_name} does not exist")

        # Todo добавить проверку наличия преподавателя на кафедре. Если нету -> ошибка
        department_with_instructors = await self._department_repo.get_with_instructors(id=department_id)
        if len(department_with_instructors.instructors) == 0:
            raise Exception("No instructors in this department")

        # Todo проверить наличие хотя бы одной группы. Если есть,
        #  отдаем студента без группы и запускаем балансировку, если нет, создаем группу
        #  и привязываем ее к преподу

        # Todo добавить задачу в bg tasks и затем отдать результат по вебсокету после балансировки

        create_schema = StudentCreate(
            **payload.model_dump(exclude={"department_name"}),
            department_id=department_id
        )

        student_orm = await self._student_repo.create(payload=create_schema)

        return StudentResponse.model_validate(student_orm)


    async def list(self) -> List[Optional[StudentResponse]]:
        all_students_orm = await self._student_repo.list()
        return [StudentResponse.model_validate(student) for student in all_students_orm]

    async def get_by_id(self, id: uuid.UUID) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        return StudentResponse.model_validate(student)

    async def create(self, payload: StudentCreate) -> StudentResponse:
        student = await self._student_repo.create(payload=payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def update(self, id: uuid.UUID, payload: StudentUpdate) -> Optional[StudentResponse]:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._student_repo.update(student, payload)
        await self._db.commit()
        return StudentResponse.model_validate(student)

    async def delete(self, id: uuid.UUID) -> None:
        student = await self._student_repo.get(id=id)
        if student is None:
            raise HTTPException(status_code=404, detail=f"Student {id} not found")
        await self._student_repo.delete(student)
        await self._db.commit()

