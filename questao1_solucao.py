import csv
import math

print("=== SOLUÇÃO QUESTÃO 1 ===")
print("Atividade Avaliativa 2 - Probabilidade e Inferência Estatística")
print()

with open('dados_politica_publica.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    dados = list(reader)

print("Dataset carregado com sucesso!")
print(f"Tamanho do dataset: {len(dados)} registros")
print()

print("a) Estimando a probabilidade de sucessos para 'Tem Internet' = 'Sim'")
print("-" * 60)

n_total = len(dados)
n_sucessos = sum(1 for row in dados if row['TemInternet'] == 'Sim')
p_estimado = n_sucessos / n_total

print(f"Total de domicílios: {n_total}")
print(f"Domicílios com internet: {n_sucessos}")
print(f"Probabilidade estimada (p̂): {p_estimado:.4f}")
print()

print("b) Cálculo de probabilidades para distribuição binomial com n=20")
print("-" * 60)

n = 20  # 20 domicílios
p = p_estimado  # probabilidade estimada

def combinacao(n, k):
    if k > n or k < 0:
        return 0
    if k == 0 or k == n:
        return 1
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

def binomial_pmf(k, n, p):
    return combinacao(n, k) * (p ** k) * ((1 - p) ** (n - k))

def binomial_cdf(k, n, p):
    return sum(binomial_pmf(i, n, p) for i in range(k + 1))

print(f"Parâmetros da binomial: n = {n}, p = {p:.4f}")
print()

prob_x_menor_10 = binomial_cdf(9, n, p)  # P(X < 10) = P(X ≤ 9)
print(f"P(X < 10) = P(X ≤ 9) = {prob_x_menor_10:.4f}")

prob_12_menor_x_leq_15 = binomial_cdf(15, n, p) - binomial_cdf(12, n, p)  # P(12 < X ≤ 15) = P(X ≤ 15) - P(X ≤ 12)
print(f"P(12 < X ≤ 15) = P(X ≤ 15) - P(X ≤ 12) = {prob_12_menor_x_leq_15:.4f}")
print()

print("c) Cálculo da esperança E[X] e variância V[X]")
print("-" * 60)

esperanca = n * p
variancia = n * p * (1 - p)

print(f"E[X] = n × p = {n} × {p:.4f} = {esperanca:.4f}")
print(f"V[X] = n × p × (1-p) = {n} × {p:.4f} × {1-p:.4f} = {variancia:.4f}")
print()

print("=== RESUMO DOS RESULTADOS ===")
print(f"a) Probabilidade estimada: {p_estimado:.4f}")
print(f"b) P(X < 10) = {prob_x_menor_10:.4f}")
print(f"   P(12 < X ≤ 15) = {prob_12_menor_x_leq_15:.4f}")
print(f"c) E[X] = {esperanca:.4f}")
print(f"   V[X] = {variancia:.4f}")