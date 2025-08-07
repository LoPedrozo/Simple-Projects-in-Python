import random
cores = {
    'limpa': '\033[m',
    'vermelho': '\033[31m',
    'verde': '\033[32m',
}
print('=== Jogo de Adivinhação ===')
maquina = random.randint(0, 10)
jogador = int(input('Digite um número entre 0 e 10: '))
if jogador == maquina:
    print(f'{cores['verde']}Parabéns! Você acertou!{cores['limpa']}')
else:
    print(f'{cores['vermelho']}Você errou! O número correto era {maquina}.{cores['limpa']}')
print('Obrigado por jogar!')
print('Até a próxima!')
input('Pressione Enter para sair...')
