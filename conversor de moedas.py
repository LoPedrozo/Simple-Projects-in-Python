print('=== Conversor de Moedas ===')
real = float(input('Digite o valor em Reais (R$): R$ '))
dolar = real / 5.25
euro = real / 5.90
libra = real / 6.90
print(f'O valor em Dólares (US$) é: US$ {dolar:.2f}')
print(f'O valor em Euros (€) é: € {euro:.2f}')
print(f'O valor em Libras (£) é: £ {libra:.2f}')
print('Obrigado por usar o conversor de moedas!')
print('Tenha um ótimo dia!')
input('Pressione Enter para sair...')
