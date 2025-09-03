import math

print("=== SOLUÇÃO QUESTÃO 2 ===")
print("Atividade Avaliativa 2 - Probabilidade e Inferência Estatística")
print()

def normal_cdf_approx(x):
    """
    Aproximação da função de distribuição cumulativa da normal padrão
    usando aproximação de Abramowitz e Stegun
    """
    if x < 0:
        return 1 - normal_cdf_approx(-x)
    
    # Constantes para aproximação
    a1 =  0.254829592
    a2 = -0.284496736
    a3 =  1.421413741
    a4 = -1.453152027
    a5 =  1.061405429
    p  =  0.3275911
    
    # Fórmula de Abramowitz e Stegun
    t = 1.0 / (1.0 + p * x)
    y = 1.0 - (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1) * t * math.exp(-x * x / 2.0) / math.sqrt(2 * math.pi)
    
    return y

print("Distribuição Normal Padrão: Z ~ N(μ=0, σ²=1)")
print("μ = 0, σ² = 1")
print()

print("a) Calculando P(0 ≤ Z ≤ 1.73)")
print("-" * 50)

# P(0 ≤ Z ≤ 1.73) = Φ(1.73) - Φ(0)
phi_1_73 = normal_cdf_approx(1.73)
phi_0 = normal_cdf_approx(0.0)
prob_a = phi_1_73 - phi_0

print(f"P(0 ≤ Z ≤ 1.73) = Φ(1.73) - Φ(0)")
print(f"P(0 ≤ Z ≤ 1.73) = {phi_1_73:.4f} - {phi_0:.4f} = {prob_a:.4f}")
print()

print("b) Calculando P(Z ≤ -1.73) e P(Z ≥ 1.73)")
print("-" * 50)

# P(Z ≤ -1.73) = Φ(-1.73)
prob_z_leq_neg_1_73 = normal_cdf_approx(-1.73)
print(f"P(Z ≤ -1.73) = Φ(-1.73) = {prob_z_leq_neg_1_73:.4f}")

# P(Z ≥ 1.73) = 1 - Φ(1.73)
prob_z_geq_1_73 = 1 - phi_1_73
print(f"P(Z ≥ 1.73) = 1 - Φ(1.73) = 1 - {phi_1_73:.4f} = {prob_z_geq_1_73:.4f}")

# Verificando simetria: P(Z ≤ -1.73) = P(Z ≥ 1.73)
print(f"Verificação de simetria: P(Z ≤ -1.73) = P(Z ≥ 1.73) = {prob_z_leq_neg_1_73:.4f}")
print()

print("c) Calculando P(0.47 ≤ Z ≤ 1.73)")
print("-" * 50)

# P(0.47 ≤ Z ≤ 1.73) = Φ(1.73) - Φ(0.47)
phi_0_47 = normal_cdf_approx(0.47)
prob_c = phi_1_73 - phi_0_47

print(f"P(0.47 ≤ Z ≤ 1.73) = Φ(1.73) - Φ(0.47)")
print(f"P(0.47 ≤ Z ≤ 1.73) = {phi_1_73:.4f} - {phi_0_47:.4f} = {prob_c:.4f}")
print()

print("=== RESUMO DOS RESULTADOS ===")
print(f"a) P(0 ≤ Z ≤ 1.73) = {prob_a:.4f}")
print(f"b) P(Z ≤ -1.73) = {prob_z_leq_neg_1_73:.4f}")
print(f"   P(Z ≥ 1.73) = {prob_z_geq_1_73:.4f}")
print(f"c) P(0.47 ≤ Z ≤ 1.73) = {prob_c:.4f}")
print()

print("=== VALORES DA FUNÇÃO DE DISTRIBUIÇÃO ===")
print(f"Φ(0) = {phi_0:.4f}")
print(f"Φ(0.47) = {phi_0_47:.4f}")
print(f"Φ(1.73) = {phi_1_73:.4f}")
print(f"Φ(-1.73) = {prob_z_leq_neg_1_73:.4f}")