from app.celery_app import celery


@celery.task(name="app.tasks.add")
def add(a: int, b: int) -> int:
    """Пример фоновой задачи Celery."""
    return a + b
