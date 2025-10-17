from dataclasses import dataclass, field

@dataclass
class Task:
    id: int
    name: str
    description: str
    status: str = field(default="em andamento")

class ToDoList:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, name: str, description: str):
        if not name or not name.strip():
            raise ValueError("Nome da tarefa não pode ser vazio.")
        task = Task(id=self._next_id, name=name.strip(), description=description or "")
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int):
        try:
            return self._tasks[task_id]
        except KeyError:
            raise KeyError(f"Tarefa com id {task_id} não existe.")

    def mark_completed(self, task_id: int):
        task = self.get_task(task_id)
        if task.status == "concluída":
            raise ValueError("Tarefa já está concluída.")
        task.status = "concluída"
        return task

    def mark_in_progress(self, task_id: int):
        task = self.get_task(task_id)
        if task.status == "concluída":
            raise ValueError("Não é possível marcar como em andamento uma tarefa já concluída.")
        task.status = "em andamento"
        return task

    def edit_task(self, task_id: int, name: str, description: str):
        if not name or not name.strip():
            raise ValueError("Nome da tarefa não pode ser vazio.")
        task = self.get_task(task_id)
        task.name = name.strip()
        task.description = description or ""
        return task

    def delete_task(self, task_id: int):
        if task_id not in self._tasks:
            raise KeyError(f"Tarefa com id {task_id} não existe.")
        del self._tasks[task_id]
