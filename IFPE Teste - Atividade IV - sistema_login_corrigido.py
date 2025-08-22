# sistema_login_corrigido.py
import time

usuarios = {
    "admin": "1234",
    "user1": "senha123",
    "user2": "abc123"
}

# Para demonstrar o D002, poderíamos ter algo assim (simplificado):
# tentativas_falhas = {} # {usuario: contagem_tentativas}
# BLOQUEIO_MAX_TENTATIVAS = 3

def exibir_menu():
    print("\n===== SISTEMA DE LOGIN =====")
    print("1. Fazer login")
    print("2. Sair")
    opcao = input("Escolha uma opção: ")
    return opcao

def login():
    print("\n>>> Login de Usuário <<<")
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    # Simulação de atraso para dificultar ataques de força bruta, mesmo sem bloqueio
    time.sleep(1) 

    if usuario in usuarios and usuarios[usuario] == senha:
        print("Login realizado com sucesso!")
        # Reiniciar tentativas_falhas[usuario] = 0 se implementado
    else:
        # D004: Mensagem genérica para segurança
        print("Usuário ou senha incorretos.")
        # D002: Lógica de incremento de tentativas falhas e potencial bloqueio aqui
        # if usuario in tentativas_falhas:
        #     tentativas_falhas[usuario] += 1
        #     if tentativas_falhas[usuario] >= BLOQUEIO_MAX_TENTATIVAS:
        #         print("Muitas tentativas falhas. Conta bloqueada temporariamente.")
        #         # Lógica para bloquear usuário (ex: adicionar em lista de bloqueados temporariamente)
        # else:
        #     tentativas_falhas[usuario] = 1

def main():
    while True:
        opcao_str = exibir_menu()
        
        # D003: Tratamento de entrada do menu
        if opcao_str.isdigit(): # Verifica se a entrada é um número
            opcao = int(opcao_str)
            if opcao == 1:
                login()
            elif opcao == 2:
                print("Saindo do sistema ...")
                break
            else:
                print("Opção inválida. Por favor, digite 1 ou 2.")
        else:
            print("Entrada inválida. Por favor, digite 1 ou 2.")

if __name__ == "__main__":
    main()