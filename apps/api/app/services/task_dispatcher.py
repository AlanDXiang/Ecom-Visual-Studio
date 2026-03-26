from threading import Thread

from redis import Redis
from rq import Queue

from app.core.config import settings
from app.services.task_execution_service import task_execution_service
from app.workers.task_runner import run_task_job


class TaskDispatcher:
    def dispatch(self, task_id: str) -> dict[str, str]:
        mode = settings.execution_mode.lower()
        if mode == "inline":
            task_execution_service.process_task(task_id)
            return {"mode": "inline", "status": "processed"}
        if mode == "thread":
            thread = Thread(target=task_execution_service.process_task, args=(task_id,), daemon=True)
            thread.start()
            return {"mode": "thread", "status": "queued"}
        if mode == "rq":
            queue = self._get_rq_queue()
            job = queue.enqueue(run_task_job, task_id)
            return {"mode": "rq", "status": "queued", "job_id": job.id}
        raise ValueError(f"Unsupported execution mode: {settings.execution_mode}")

    def _get_rq_queue(self) -> Queue:
        connection = Redis.from_url(settings.redis_url)
        return Queue(settings.queue_name, connection=connection)


task_dispatcher = TaskDispatcher()
