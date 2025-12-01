from day_scheduler.database import Session, engine, Base
from day_scheduler.models import Task

def main():
    session = Session()

    while True:
        print("\nOptions: 1) Add Task  2) List Tasks  3) Quit")
        choice = input("Choose: ")

        if choice == "1":
            title = input("Task title: ")
            desc = input("Description: ")
            task = Task(title=title, description=desc)
            session.add(task)
            session.commit()
            print("✅ Task added!")

        elif choice == "2":
            tasks = session.query(Task).all()
            if not tasks:
                print("No tasks yet!")
            else:
                for t in tasks:
                    print(f"{t.id}. {t.title} - {t.description}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")
