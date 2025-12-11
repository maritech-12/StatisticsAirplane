# valores semana 1
v1 = 15
v2 = 22
v3 = 18
v4 = 25
v5 = 17
v6 = 21

# média
media1 = (v1 + v2 + v3 + v4 + v5 + v6) / 6

# mediana
mediana1 = (18 + 21) / 2

# não tem número repetido
moda1 = "sem moda"

# amplitude (maior menos menor)
amplitude1 = 25 - 15

# desvio padrão
dp1 = (
    (v1 - media1)**2 +
    (v2 - media1)**2 +
    (v3 - media1)**2 +
    (v4 - media1)**2 +
    (v5 - media1)**2 +
    (v6 - media1)**2
) / 6
dp1 = dp1 ** 0.5

print("===== SEMANA 1 =====")
print("Média:", media1)
print("Mediana:", mediana1)
print("Moda:", moda1)
print("Amplitude:", amplitude1)
print("Desvio Padrão:", dp1)




# semana 2
x1 = 20
x2 = 25
x3 = 19
x4 = 28
x5 = 23
x6 = 30

# média
media2 = (x1 + x2 + x3 + x4 + x5 + x6) / 6

# valores ordenados manualmente:
# 19, 20, 23, 25, 28, 30
mediana2 = (23 + 25) / 2

# sem moda
moda2 = "sem moda"

# amplitude
amplitude2 = 30 - 19

# desvio padrão
dp2 = (
    (x1 - media2)**2 +
    (x2 - media2)**2 +
    (x3 - media2)**2 +
    (x4 - media2)**2 +
    (x5 - media2)**2 +
    (x6 - media2)**2
) / 6
dp2 = dp2 ** 0.5

print("\n===== SEMANA 2 =====")
print("Média:", media2)
print("Mediana:", mediana2)
print("Moda:", moda2)
print("Amplitude:", amplitude2)
print("Desvio Padrão:", dp2)