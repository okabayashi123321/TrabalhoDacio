import unittest
from todo_app import ToDoList

class TestToDoTDD(unittest.TestCase):
    def setUp(self):
        self.todo = ToDoList()

    def test_add_task_valid(self):
        task = self.todo.add_task("Comprar leite", "Ir ao supermercado comprar 2L")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.name, "Comprar leite")
        self.assertEqual(task.description, "Ir ao supermercado comprar 2L")
        self.assertEqual(task.status, "em andamento")

    def test_add_task_empty_name_raises(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "Sem nome")
        with self.assertRaises(ValueError):
            self.todo.add_task("   ", "Somente espaços")

    def test_mark_completed_changes_status(self):
        task = self.todo.add_task("Tarefa", "Descrição")
        self.todo.mark_completed(task.id)
        self.assertEqual(self.todo.get_task(task.id).status, "concluída")

    def test_mark_completed_already_completed_raises(self):
        task = self.todo.add_task("Tarefa", "Descrição")
        self.todo.mark_completed(task.id)
        with self.assertRaises(ValueError):
            self.todo.mark_completed(task.id)

    def test_mark_in_progress(self):
        task = self.todo.add_task("Tarefa", "Descrição")
        self.todo.mark_in_progress(task.id)
        self.assertEqual(self.todo.get_task(task.id).status, "em andamento")

    def test_mark_in_progress_on_completed_raises(self):
        task = self.todo.add_task("Tarefa", "Descrição")
        self.todo.mark_completed(task.id)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(task.id)

    def test_edit_task_updates_fields(self):
        task = self.todo.add_task("Nome antigo", "Desc antiga")
        updated = self.todo.edit_task(task.id, "Nome novo", "Desc nova")
        self.assertEqual(updated.name, "Nome novo")
        self.assertEqual(updated.description, "Desc nova")

    def test_edit_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task(999, "Qualquer", "Qualquer")

    def test_delete_task_removes(self):
        task = self.todo.add_task("Para deletar", "Descrição")
        self.todo.delete_task(task.id)
        with self.assertRaises(KeyError):
            self.todo.get_task(task.id)

    def test_delete_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task(12345)


if __name__ == "__main__":
    unittest.main()
