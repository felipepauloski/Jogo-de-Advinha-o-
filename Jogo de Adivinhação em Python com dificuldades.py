# Jogo de Adivinhação em Python com dificuldades diferentes

import random # Importa a biblioteca random para gerar números aleatórios

def jogar_adivinhação(): 
   
   while True:
    print("\nBem-vindo ao jogo de adivinhação!")
    print("Escolha um nível de dificuldade:")
    print("1. Fácil (10 tentativas)")
    print("2. Médio (7 tentativas)")
    print("3. Difícil (5 tentativas)")
    print("Estou pensando em um número entre 1 e 100.")

# 0. Nível de dificuldade
    
    while True:
        nivel = input("Digite o número correspondente ao nível desejado (1, 2 ou 3): ")
        if nivel == "1":
            max_tentativas = 10
            break
        elif nivel == "2":
            max_tentativas = 7
            break
        elif nivel == "3":
            max_tentativas = 5
            break
        else:
            print("Por favor, digite um nível válido (1, 2 ou 3).")

# 1. Configuração inicial do jogo

    numero_secreto = random.randint(1, 100) # Gera um número aleatório entre 1 e 100
    tentativas = 0 # Inicializa o contador de tentativas
    acertou = False # Inicializa a variável de acerto como False

    # 2. Loop principal do jogo

    while not acertou and tentativas < max_tentativas:
      
        # 3. Tratamento de erro caso o usuário digite algo que não seja um número
        
        try:
            palpite = int(input("\nDigite o seu palpite: ")) # Solicita ao usuário que digite um palpite
        except ValueError:
            print("Por favor, digite um número válido.") # Mensagem de erro caso o usuário não digite um número
            continue # Retorna ao início do loop para solicitar um novo palpite

        # Validação do palpite para garantir que esteja dentro do intervalo permitido
        
        if palpite < 1 or palpite > 100:
            print("Por favor, digite um número entre 1 e 100.") # Mensagem de erro caso o palpite esteja fora do intervalo
            continue # Retorna ao início do loop para solicitar um novo palpite

        tentativas += 1 # Incrementa o contador de tentativas

        # 4. Verificação do palpite do usuário
        
        if palpite == numero_secreto:
            acertou = True 
            print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.") # Mensagem de sucesso caso o usuário acerte
        elif palpite < numero_secreto:
            print("O número secreto é maior do que o seu palpite.") # Dica caso o palpite seja menor que o número secreto
        else:
            print("O número secreto é menor do que o seu palpite.") # Dica caso o palpite seja maior que o número secreto

    # Mensagem final caso o usuário não acerte dentro do número máximo de tentativas

    if not acertou:
        print(f"\nFim de jogo! Suas tentativas acabaram. O número secreto era {numero_secreto}.") # Mensagem de fim de jogo caso o usuário não acerte

# 5. Execução do jogo

if __name__ == "__main__":
    jogar_adivinhação() # Chama a função para iniciar o jogo