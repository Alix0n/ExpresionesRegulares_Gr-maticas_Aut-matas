import re

def arden(K, L):
    if K == "":
        return L           # no hay recursión
    if L == "":
        return f"({K})*"   # solo parte recursiva
    return f"({K})*{L}"


def simplify(expr):
    return expr.replace("ε", "")



def convert_to_python_regex(expr):
    """
    Convierte expresiones con:
       concatenación: ab
       estrella: a*
       unión: (a + b)
    A una expresión válida de Python:
       • concat se mantiene
       • estrella * se mantiene
       • unión + → |
       • ε → cadena vacía
    """
    expr = expr.replace(" ", "")
    expr = expr.replace("+", "|")
    expr = expr.replace("ε", "")
    return expr

# 1. Resolución de R1
print("1) Resolución de R1")
print("R1 = bR1 + aR3")

K1 = "b"     # parte recursiva
L1 = "aR3"   # parte libre

R1 = arden(K1, L1)     # R1 = b* a R3
print("=> R1 =", R1)
print()

# 2. Resolución de R2

print("2) Resolución de R2")
print("R2 = aR2 + bR3")

K2 = "a"
L2 = "bR3"

R2 = arden(K2, L2)     # R2 = a* b R3
print("=> R2 =", R2)
print()

# 3. Resolución de R3

print("3) Resolución de R3")
print("R3 = aR0 + bR2")

# sustituimos R2
R3_eq = f"aR0 + b({R2})"
print("Sustituyendo R2 =>", R3_eq)

# reorganización para Arden:
# R3 = (ba* b)R3 + aR0
K3 = "ba*b"
L3 = "aR0"

R3 = arden(K3, L3)    
print("=> R3 =", R3)
print()

# 4. Resolución de R0

print("4) Resolución de R0")
print("R0 = aR1 + bR2 + ε")

# sustituimos R1 y R2
part1 = f"a({R1})"
part2 = f"b({R2})"
R0_eq = f"{part1} + {part2} + ε"
print("Sustituyendo R1 y R2 =>", R0_eq)

# sustituimos R3 dentro de ellas
part1_s = f"a(b* a R3)".replace("R3", R3)
part2_s = f"b(a* b R3)".replace("R3", R3)

# reorganizamos antes de aplicar Arden
K0 = f"((ab* a) + (ba* b))(ba* b)*a"
L0 = "ε"

R0 = arden(K0, L0)

print("=> R0 =", R0)
print()

print("========================================")
print("Expresión regular final del autómata:")
print("ER =", R0)
print("========================================")

python_regex = convert_to_python_regex(R0)
final_regex = f"^{python_regex}$"   #

test_strings = [
    "", "abaaaaa", "aaa", "abbbbbaababa", "bababbbba",
    "aa", "abab", "bababa", "abaaaaa"
]

print("\n========== VALIDACIÓN DE CADENAS ==========\n")
print(f"{'Cadena':<25}{'Resultado':<10}")
print("-" * 40)

for s in test_strings:
    result = "Aceptada" if re.fullmatch(final_regex, s) else "Rechazada"
    print(f"{s:<25}{result:<10}")