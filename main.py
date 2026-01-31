from storage import load_tasks, save_tasks
from tasks import create_task, mark_done, sort_tasks


def print_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("\nNenhuma tarefa cadastrada.\n")
        return

    print("\n=== SUAS TAREFAS ===")
    for t in tasks:
        status_icon = "✅" if t["status"] == "concluida" else "⏳"
        print(
            f'{status_icon} [{t["id"]}] {t["title"]} | prazo: {t["due_date"]} | '
            f'prioridade: {t["priority"]} | categoria: {t["category"]}'
        )
    print()


def menu():
    while True:
        tasks = load_tasks()
        tasks = sort_tasks(tasks)

        print("UrbanFlow - Menu")
        print("1 - Criar tarefa")
        print("2 - Listar tarefas")
        print("3 - Marcar como concluída")
        print("0 - Sair")

        choice = input("\nEscolha: ").strip()

        if choice == "1":
            title = input("Título: ")
            due_date = input("Prazo (DD-MM-YYYY): ")
            priority = input("Prioridade (baixa/media/alta): ").lower().strip()
            category = input("Categoria (estudo/trabalho/pessoal): ")

            try:
                new_task = create_task(tasks, title, due_date, priority, category)
                tasks.append(new_task)
                save_tasks(tasks)
                print("\n✅ Tarefa criada!\n")
            except ValueError as e:
                print(f"\n❌ Erro: {e}\n")

        elif choice == "2":
            print_tasks(tasks)

        elif choice == "3":
            try:
                task_id = int(input("ID da tarefa: "))
            except ValueError:
                print("\n❌ ID inválido.\n")
                continue

            if mark_done(tasks, task_id):
                save_tasks(tasks)
                print("\n✅ Marcada como concluída!\n")
            else:
                print("\n❌ Tarefa não encontrada.\n")

        elif choice == "0":
            print("\nAté mais! 👋")
            break

        else:
            print("\n❌ Opção inválida.\n")


if __name__ == "__main__":
    menu()