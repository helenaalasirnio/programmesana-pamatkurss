"""
Autors: Helena Sofia Alasirnio
Datums: 02.12.2026
Mērķis: Savākt spēlētāja varoņa datus (vārdu, uzbrukuma spēku un veiksmes koeficientu) duelim.
"""
# 1 Ievade datu tipu pārveidošanu
vārds = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
# 2 Matemātiskais modelis
# Punktus aprēķina no spēka, veiksmes un vārda garuma.
rezultats = (speks ** 2) * veiksme + len(vārds)
# 3. Rezultata izvade
print(f"{vārds} dueli iegust {rezultats:.1f} punktus!")