from math import sqrt

def similarite(a, b):
    produit = a[0]*b[0] + a[1]*b[1]
    norme_a = sqrt(a[0]**2 + a[1]**2)
    norme_b = sqrt(b[0]**2 + b[1]**2)
    return produit / (norme_a * norme_b)

football = [0.9, 0.1]
riz = [0.1, 0.9]
question = [1.0, 0.0]

print("football :", similarite(question, football))
print("riz :", similarite(question, riz))