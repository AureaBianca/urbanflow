import json
from pathlib import Path

#onde serão salvos os dados
DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "tasks.json"

#para garantir que a pasta e o arquivo existam
def ensure_data_file():
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]" , encoding= "utf-8")

#carrega as tarefas do JSON
def load_tasks() ->list[dict]:
    ensure_data_file()
    content = DATA_FILE.read_text(encoding="utf-8")
    return json.loads(content)

#para salvar tarefas no JSON
def save_tasks(tasks: list[dict]) -> None:
    ensure_data_file()
    DATA_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


    