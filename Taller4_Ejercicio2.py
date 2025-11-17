
# Parte A: L2 = { a^n b^(2n) | n ≥ 1 }

def pump_regular_L2(p=2):
    print("=== Parte A: Lema de Bombeo para Regularidad (L2) ===")

    # w = a^p b^(2p)
    w = "a" * p + "b" * (2 * p)
    print(f"w = {w}")

    # Descomposición dada en el ejercicio:
    x = "a"
    y = "a"
    z = "b" * (2 * p)

    print(f"x = '{x}', y = '{y}', z = '{z}'")

    # Bombeo con k = 0
    pumped = x + "" + z
    print("\nBombeo con k = 0:")
    print(f"xy^0z = {pumped}")

    # Verificación de pertenencia
    a_count = pumped.count("a")
    b_count = pumped.count("b")
    belongs = (b_count == 2 * a_count and a_count >= 1)

    print("\n¿Pertenece a L2?:", "Sí" if belongs else "No")
    print("Conclusión: L2 NO es regular.\n")

# Parte B: L3 = { a^n b^n c^n d^n | n ≥ 1 }

def pump_cfl_L3(n=4):
    print("=== Parte B: Lema de Bombeo para CFL (L3) ===")

    # w = a^n b^n c^n d^n
    w = "a" * n + "b" * n + "c" * n + "d" * n
    print(f"w = {w}")

    # Descomposición del ejercicio
    u = "aa"
    v = "aa"
    x = "b"
    y = "b"
    z = "bbccccdddd"

    print(f"u = '{u}', v = '{v}', x = '{x}', y = '{y}', z = '{z}'")

    # Bombeo con i = 2
    pumped = u + v * 2 + x + y * 2 + z

    print("\nBombeo con i = 2:")
    print(f"uv^2xy^2z = {pumped}")

    # Verificación
    a_count = pumped.count("a")
    b_count = pumped.count("b")
    c_count = pumped.count("c")
    d_count = pumped.count("d")
    belongs = (a_count == b_count == c_count == d_count)

    print("\n¿Pertenece a L3?:", "Sí" if belongs else "No")
    print("Conclusión: L3 NO es libre de contexto.\n")

if __name__ == "__main__":
    pump_regular_L2()
    pump_cfl_L3()
