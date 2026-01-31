from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Literal

Priority = Literal["baixa", "média", "alta"]
Status = Literal["pendente", "concluída"]

@dataclass
class Task:
    id: int
    title: str
    due_date: str #DD-mm+-YYYY
    priority: str
    categoria: str
    status: Status = "pendente"
    created_at: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

def today_iso() ->str:
    return datetime.now() .strftime("%d-%m-%Y")

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str,"%d-%m-%Y")
        return True
    except ValueError:
        return False
    
def next_id(tasks: list[dict]) -> int:
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1

def create_task(tasks: list[dict], title: str, due_date: str, pririty: str, category: str) -> dict:
    if not validate_date(due_date):
        raise ValueError("Data inválida. Use o formato DD-MM-AAAA (ex: 30-01-2026).")
    
    if Priority not in {"baixa", "média", "alta"}:
        raise ValueError("Prioridade inválid. Use: baixa, média, alta")
    
    task = Task(
        id=next_id(tasks),
        title=title.strip(),
        due_date=due_date,
        priority=priority,  # type: ignore
        category=category.strip(),
        created_at=today_iso()
    )
    return task.to_dict()

def mark_done(tasks: list[dict], task_id: int) ->bool:
    for t in tasks:
        if t["id"] == task_id:
            t["status"] = "concluída"
            return True
    return False
    
def sort_tasks(tasks: list[dict]) -> list[dict]:
    priority_order = {"alta": 0, "media": 1, "baixa": 2}
    return sorted(
        tasks,
        key=lambda t: (t["status"] == "concluida", t["due_date"], priority_order.get(t["priority"], 99))
    )