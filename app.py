# Importação da biblioteca necessária
from colorama import Fore, Style, init

# Inicializa o colorama (necessário no Windows)
init()

# Lista com as mensagens de cada nível do reservatório
niveis_reservatorio = [
    "Nível 1 - Muito baixo (CRÍTICO)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (ALERTA)"
]

# Função responsável por definir a cor conforme o nível
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Style.RESET_ALL

# Simulação do nível atual do reservatório
nivel_atual = 5  # valor de 1 a 5

# Obtém a cor correspondente
cor = definir_cor(nivel_atual)

# Exibe a mensagem no terminal com cor
print(cor + niveis_reservatorio[nivel_atual - 1])

# Restaura o estilo padrão do terminal
print(Style.RESET_ALL)