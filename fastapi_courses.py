from fastapi import APIRouter, FastAPI, HTTPException, status
from pydantic import BaseModel, RootModel

app = FastAPI(title="courses-service")

# Роутер с общим префиксом и тегом для Swagger
courses_router = APIRouter(
    prefix="/api/v1/courses",
    tags=["courses-service"]
)


class CourseIn(BaseModel):
    """
    Входные данные курса (создание и обновление), без id.
    """
    title: str  # Название курса
    max_score: int  # Максимальный балл
    min_score: int  # Минимальный проходной балл
    description: str  # Краткое описание курса


class CourseOut(CourseIn):
    """
    Данные курса в ответе, включая его id.
    """
    id: int  # Уникальный идентификатор курса


class CoursesStore(RootModel):
    """
    In-memory хранилище курсов вместо реальной базы данных.
    """
    root: list[CourseOut]

    def find(self, course_id: int) -> CourseOut | None:
        """
        Находит курс по id.

        :param course_id: Идентификатор курса.
        :return: Курс или None, если он не найден.
        """
        return next(
            filter(lambda course: course.id == course_id, self.root),
            None
        )

    def create(self, course_in: CourseIn) -> CourseOut:
        """
        Создает новый курс и присваивает ему следующий id.

        :param course_in: Данные нового курса.
        :return: Созданный курс.
        """
        # Берем максимальный id, а не длину списка,
        # чтобы после удаления курсов id не повторялись
        course_id = max((course.id for course in self.root), default=0) + 1
        course = CourseOut(id=course_id, **course_in.model_dump())
        self.root.append(course)
        return course

    def update(self, course_id: int, course_in: CourseIn) -> CourseOut:
        """
        Обновляет существующий курс.

        :param course_id: Идентификатор курса.
        :param course_in: Новые данные курса.
        :return: Обновленный курс.
        """
        index = next(
            index for index, course in enumerate(self.root)
            if course.id == course_id
        )
        updated = CourseOut(id=course_id, **course_in.model_dump())
        self.root[index] = updated
        return updated

    def delete(self, course_id: int) -> None:
        """
        Удаляет курс из хранилища.

        :param course_id: Идентификатор курса.
        """
        self.root = [course for course in self.root if course.id != course_id]


# Хранилище изначально пустое
store = CoursesStore(root=[])


@courses_router.get("/{course_id}", response_model=CourseOut)
async def get_course(course_id: int):
    """
    Возвращает курс по id или 404, если он не найден.
    """
    if not (course := store.find(course_id)):
        raise HTTPException(
            detail=f"Course with id {course_id} not found",
            status_code=status.HTTP_404_NOT_FOUND
        )

    return course


@courses_router.get("", response_model=list[CourseOut])
async def get_courses():
    """
    Возвращает список всех курсов.
    """
    return store.root


@courses_router.post(
    "",
    response_model=CourseOut,
    status_code=status.HTTP_201_CREATED
)
async def create_course(course: CourseIn):
    """
    Создает новый курс и возвращает его данные с id.
    """
    return store.create(course)


@courses_router.put("/{course_id}", response_model=CourseOut)
async def update_course(course_id: int, course: CourseIn):
    """
    Обновляет курс по id или возвращает 404, если он не найден.
    """
    if not store.find(course_id):
        raise HTTPException(
            detail=f"Course with id {course_id} not found",
            status_code=status.HTTP_404_NOT_FOUND
        )

    return store.update(course_id, course)


@courses_router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(course_id: int):
    """
    Удаляет курс по id или возвращает 404, если он не найден.
    """
    if not store.find(course_id):
        raise HTTPException(
            detail=f"Course with id {course_id} not found",
            status_code=status.HTTP_404_NOT_FOUND
        )

    store.delete(course_id)


# Подключаем роутер к приложению
app.include_router(courses_router)
