class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def mark_done(self):
        self.done = True

    def __str__(self):
        box = "[x]" if self.done else "[]"
        return f"{box}{self.title}"


class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        task = Task(title)
        self.tasks.append(task)

    def list(self):
        for idx, task in enumerate(self.tasks, start=1):
            print(f"{idx}:{task}")

    def complete(self, index):
        if 1 <= index <= len(self.tasks):
            self.tasks[index - 1].mark_done()
        else:
            print("そんな番号のタスクはないよ")

    def remove(self, index):
        if 1 <= index <= len(self.tasks):
            removed = self.tasks.pop(index - 1)
            print(f"『{removed.title}』を削除したよ")
        else:
            print("そんな番号はないよ")


todo = TodoList()
todo.add("買い物")
todo.add("勉強")


todo.complete(1)  # 1番目を完了にする
todo.list()
