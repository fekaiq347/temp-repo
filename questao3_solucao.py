import csv
import math

print("=== SOLUÇÃO QUESTÃO 3 ===")
print("Atividade Avaliativa 2 - Probabilidade e Inferência Estatística")
print()

with open('dados_politica_publica.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    dados = list(reader)

renda_antes = [float(row['RendaAntes']) for row in dados]

print(f"Dados de 'Renda Antes' extraídos: {len(renda_antes)} registros")
print()

def normal_cdf_approx(x):
    """
    Aproximação da função de distribuição cumulativa da normal padrão
    """
    if x < 0:
        return 1 - normal_cdf_approx(-x)
    
    a1 =  0.254829592
    a2 = -0.284496736
    a3 =  1.421413741
    a4 = -1.453152027
    a5 =  1.061405429
    p  =  0.3275911
    
    t = 1.0 / (1.0 + p * x)
    y = 1.0 - (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1) * t * math.exp(-x * x / 2.0) / math.sqrt(2 * math.pi)
    
    return y

print("a) Estimando μ̂ e σ̂ para a variável 'Renda Antes'")
print("-" * 60)

n = len(renda_antes)
mu_hat = sum(renda_antes) / n

variancia_amostral = sum((x - mu_hat) ** 2 for x in renda_antes) / (n - 1)
sigma_hat = math.sqrt(variancia_amostral)

print(f"Número de observações (n): {n}")
print(f"Média amostral (μ̂): {mu_hat:.2f}")
print(f"Desvio padrão amostral (σ̂): {sigma_hat:.2f}")
print(f"Variância amostral: {variancia_amostral:.2f}")
print()

print("Assumindo X ~ N(μ̂, σ̂²), temos X ~ N({:.2f}, {:.2f}²)".format(mu_hat, sigma_hat))
print()

print("b) Calculando P(X ≤ 1000)")
print("-" * 40)

# Padronização: Z = (X - μ) / σ
z_1000 = (1000 - mu_hat) / sigma_hat
prob_x_leq_1000 = normal_cdf_approx(z_1000)

print(f"P(X ≤ 1000) = P(Z ≤ (1000 - {mu_hat:.2f}) / {sigma_hat:.2f})")
print(f"P(X ≤ 1000) = P(Z ≤ {z_1000:.4f})")
print(f"P(X ≤ 1000) = Φ({z_1000:.4f}) = {prob_x_leq_1000:.4f}")
print()

print("c) Calculando P(X ≥ 3000)")
print("-" * 40)

# Padronização: Z = (X - μ) / σ
z_3000 = (3000 - mu_hat) / sigma_hat
prob_x_geq_3000 = 1 - normal_cdf_approx(z_3000)

print(f"P(X ≥ 3000) = P(Z ≥ (3000 - {mu_hat:.2f}) / {sigma_hat:.2f})")
print(f"P(X ≥ 3000) = P(Z ≥ {z_3000:.4f})")
print(f"P(X ≥ 3000) = 1 - Φ({z_3000:.4f}) = 1 - {normal_cdf_approx(z_3000):.4f} = {prob_x_geq_3000:.4f}")
print()

print("=== RESUMO DOS RESULTADOS ===")
print(f"a) μ̂ = {mu_hat:.2f}")
print(f"   σ̂ = {sigma_hat:.2f}")
print(f"b) P(X ≤ 1000) = {prob_x_leq_1000:.4f}")
print(f"c) P(X ≥ 3000) = {prob_x_geq_3000:.4f}")
print()

print("=== ESTATÍSTICAS DESCRITIVAS ADICIONAIS ===")
renda_ordenada = sorted(renda_antes)
mediana = renda_ordenada[n//2] if n % 2 == 1 else (renda_ordenada[n//2-1] + renda_ordenada[n//2]) / 2
valor_min = min(renda_antes)
valor_max = max(renda_antes)

print(f"Valor mínimo: R$ {valor_min:.2f}")
print(f"Valor máximo: R$ {valor_max:.2f}")
print(f"Mediana: R$ {mediana:.2f}")
print(f"Distribuição assumida: X ~ N({mu_hat:.2f}, {sigma_hat:.2f}²)")