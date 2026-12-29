import sys
from pathlib import Path

FILE = Path("tasks.txt")
tasks = FILE.read_text(encoding="utf-8").splitlines() if FILE.exists() else []
args = sys.argv[1:]

if args[:1] == ["add"] and len(args) > 1:
    tasks.append(" ".join(args[1:]))
elif args[:1] == ["done"] and len(args) == 2 and args[1].isdecimal() and 0 < int(args[1]) <= len(tasks):
    tasks.pop(int(args[1]) - 1)
elif args != ["list"]:
    sys.exit("Use: todo.py add TEXT | list | done NUMBER")

FILE.write_text("\n".join(tasks), encoding="utf-8")
for number, task in enumerate(tasks, 1):
    print(number, task)
