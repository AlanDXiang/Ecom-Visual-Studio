from sqlalchemy.orm import Session

from app.db.models import Task, TaskOutput


class TaskRepository:
    def list_tasks(self, db: Session) -> list[Task]:
        return db.query(Task).order_by(Task.created_at.desc()).all()

    def get_task(self, db: Session, task_id: str) -> Task | None:
        return db.query(Task).filter(Task.id == task_id, Task.deleted_at.is_(None)).first()

    def create_task(self, db: Session, task: Task) -> Task:
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    def replace_outputs(self, db: Session, task_id: str, outputs: list[TaskOutput]) -> list[TaskOutput]:
        db.query(TaskOutput).filter(TaskOutput.task_id == task_id).delete()
        for output in outputs:
            db.add(output)
        db.commit()
        return outputs

    def list_outputs(self, db: Session, task_id: str) -> list[TaskOutput]:
        return db.query(TaskOutput).filter(TaskOutput.task_id == task_id).order_by(TaskOutput.created_at.asc()).all()


task_repository = TaskRepository()
