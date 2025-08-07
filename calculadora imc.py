cores = {
    'limpa': '\033[m',
    'vermelho': '\033[31m',
    'verde': '\033[32m',
    'amarelo': '\033[33m',

}
print('=== Calculadora de IMC ===')
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso / (altura ** 2)
print(f"Seu IMC é: {imc:.2f}")
if imc < 18.5:
    print(f'{cores['vermelho']}Você está abaixo do peso.{cores['limpa']}')
elif 18.5 <= imc < 24.9:
    print(f'{cores['verde']}Você está com peso normal.{cores['limpa']}')
elif 25 <= imc < 29.9:
    print(f'{cores['amarelo']}Você está com sobrepeso.{cores['limpa']}')
elif 30 <= imc < 34.9:
    print(f'{cores['vermelho']}Você está com obesidade grau 1.{cores['limpa']}')
elif 35 <= imc < 39.9:
    print(f'{cores['vermelho']}Você está com obesidade grau 2.{cores['limpa']}')
else:
    print(f'{cores['vermelho']}Você está com obesidade grau 3 ou mórbida.{cores['limpa']}')
print('Obrigado por usar a calculadora de IMC!')
print('Tenha um ótimo dia!')
input('Pressione Enter para sair...')
