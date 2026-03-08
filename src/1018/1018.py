dinheiro = int(input())

# Variaveis para guardar a quantidade de cada nota
# que vao compor o valor do dinheiro
notas100 = 0
notas50 = 0
notas20 = 0
notas10 = 0
notas5 = 0
notas2 = 0
notas1 = 0

# Variavel auxiliar para guardar o valor de dinheiro restante, ou seja,
# o valor de dinheiro que ainda precisa ser composto pelas notas.
dinheiroRestante = dinheiro

# Enquanto ainda houver dinheiro restante,
# o programa continua a verificar quais notas podem ser usadas
# para compor o valor de dinheiro restante.
while (dinheiroRestante != 0):
    if dinheiroRestante >= 100:
        notas100 = dinheiroRestante // 100
        dinheiroRestante -= notas100 * 100
    elif dinheiroRestante >= 50:
        notas50 = dinheiroRestante // 50
        dinheiroRestante -= notas50 * 50
    elif dinheiroRestante >= 20:
        notas20 = dinheiroRestante // 20
        dinheiroRestante -= notas20 * 20
    elif dinheiroRestante >= 10:
        notas10 = dinheiroRestante // 10
        dinheiroRestante -= notas10 * 10
    elif dinheiroRestante >= 5:
        notas5 = dinheiroRestante // 5
        dinheiroRestante -= notas5 * 5
    elif dinheiroRestante >= 2:
        notas2 = dinheiroRestante // 2
        dinheiroRestante -= notas2 * 2
    elif dinheiroRestante >= 1:
        notas1 = dinheiroRestante // 1
        dinheiroRestante -= notas1 * 1

print(f"{dinheiro}")
print(f"{notas100} nota(s) de R$ 100,00")
print(f"{notas50} nota(s) de R$ 50,00")
print(f"{notas20} nota(s) de R$ 20,00")
print(f"{notas10} nota(s) de R$ 10,00")
print(f"{notas5} nota(s) de R$ 5,00")
print(f"{notas2} nota(s) de R$ 2,00")
print(f"{notas1} nota(s) de R$ 1,00")