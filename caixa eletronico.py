print("=== Caixa Eletrônico ===")
valor = int(input("Valor do saque (apenas inteiros): R$ "))

resto = valor
for nota in (200, 100, 50, 20, 10, 5, 2, 1):
    qtd = resto // nota
    if qtd:
        print(f"{qtd} nota(s) de R$ {nota}")
    resto %= nota
