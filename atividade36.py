# Sistema de Avaliação de Software
# Peça três notas (usabilidade, desempenho e segurança).
# O sistema será Aprovado se todas as notas forem ≥ 7.
# Se pelo menos uma for menor que 5, exiba “Reprovado”.
# Caso contrário, exiba “Necessita melhorias”.
notas = {
    "usabilidade": float(input("Digite sua nota em usabilidade: ")),
    "desempenho": float(input("Digite sua nota em desempenho: ")),
    "segurança": float(input("Digite sua nota em segurança: "))
}
if notas["usabilidade"] >= 7 and (notas["desempenho"] >= 7 and notas["segurança"] >= 7):
    print("Aprovado!")
elif notas["usabilidade"] <= 6 or notas["desempenho"] <= 6 or notas["segurança"] <= 6 :
    print("Reprovado.")
else:
    print("Necessita melhorias.")