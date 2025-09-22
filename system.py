class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []
        self.contador_id = 1

    def adicionar_tarefa(self, descricao):
        """Adiciona uma nova tarefa à lista"""
        tarefa = {
            'id': self.contador_id,
            'descricao': descricao,
            'concluida': False
        }
        self.tarefas.append(tarefa)
        self.contador_id += 1
        print(f"Tarefa '{descricao}' adicionada com sucesso!")

    def listar_tarefas(self):
        """Lista todas as tarefas"""
        if not self.tarefas:
            print("Nenhuma tarefa encontrada.")
            return

        print("\n--- Lista de Tarefas ---")
        for tarefa in self.tarefas:
            status = "✓" if tarefa['concluida'] else "✗"
            print(f"{tarefa['id']}. [{status}] {tarefa['descricao']}")

    def marcar_concluida(self, id_tarefa):
        """Marca uma tarefa como concluída"""
        for tarefa in self.tarefas:
            if tarefa['id'] == id_tarefa:
                tarefa['concluida'] = True
                print(
                    f"Tarefa '{tarefa['descricao']}' marcada como concluída!")
                return
        print("Tarefa não encontrada.")

    def remover_tarefa(self, id_tarefa):
        """Remove uma tarefa da lista"""
        for i, tarefa in enumerate(self.tarefas):
            if tarefa['id'] == id_tarefa:
                tarefa_removida = self.tarefas.pop(i)
                print(f"Tarefa '{tarefa_removida['descricao']}' removida!")
                return
        print("Tarefa não encontrada.")

    def estatisticas(self):
        """Mostra estatísticas das tarefas"""
        total = len(self.tarefas)
        concluidas = sum(1 for tarefa in self.tarefas if tarefa['concluida'])
        pendentes = total - concluidas

        print(f"\n--- Estatísticas ---")
        print(f"Total de tarefas: {total}")
        print(f"Concluídas: {concluidas}")
        print(f"Pendentes: {pendentes}")

# Função principal para interação com o usuário


def main():
    gerenciador = GerenciadorTarefas()

    while True:
        print("\n" + "="*40)
        print("SISTEMA DE GERENCIAMENTO DE TAREFAS")
        print("="*40)
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Remover tarefa")
        print("5. Estatísticas")
        print("6. Sair")

        opcao = input("\nEscolha uma opção (1-6): ")

        if opcao == '1':
            descricao = input("Digite a descrição da tarefa: ")
            gerenciador.adicionar_tarefa(descricao)

        elif opcao == '2':
            gerenciador.listar_tarefas()

        elif opcao == '3':
            try:
                id_tarefa = int(
                    input("Digite o ID da tarefa a marcar como concluída: "))
                gerenciador.marcar_concluida(id_tarefa)
            except ValueError:
                print("Por favor, digite um número válido.")

        elif opcao == '4':
            try:
                id_tarefa = int(input("Digite o ID da tarefa a remover: "))
                gerenciador.remover_tarefa(id_tarefa)
            except ValueError:
                print("Por favor, digite um número válido.")

        elif opcao == '5':
            gerenciador.estatisticas()

        elif opcao == '6':
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")


# Executar o programa
if __name__ == "__main__":
    main()
