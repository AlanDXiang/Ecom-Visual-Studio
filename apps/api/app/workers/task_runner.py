from app.services.task_execution_service import task_execution_service


def run_task_job(task_id: str) -> None:
    task_execution_service.process_task(task_id)
