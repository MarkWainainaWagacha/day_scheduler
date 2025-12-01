from day_scheduler.database import Base, engine
from day_scheduler.models import Task
from day_scheduler.cli import main

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    main()
