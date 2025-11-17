 
grammar = {
    "S": [
        ("b", "S"),   # S → bS
        ("a", "A"),   # S → aA
        ("", None)    # S → λ
    ],
    "A": [
        ("a", "A"),   # A → aA
        ("b", "B"),   # A → bB
        ("", None)    # A → λ
    ],
    "B": [
        ("b", "A"),   # B → bA
        ("", None)    # B → λ
    ]
}

def derives(w, var="S"):
    if w == "" and any(p[0] == "" for p in grammar[var]):
        return True

    for terminal, next_var in grammar[var]:
        if terminal == "":
            continue

        if w.startswith(terminal):
            if next_var is None and len(w) == 1:
                return True
            if next_var is not None and derives(w[len(terminal):], next_var):
                return True

    return False

#AFD equivalente a la gramática regular 1

afd = {
    "q0": {"a": "q1", "b": "q0"},  
    "q1": {"a": "q1", "b": "q2"},  
    "q2": {"b": "q1"}              
}

accepting = {"q0", "q1", "q2"}

def afd_accepts(w):
    state = "q0"
    for c in w:
        if c not in {"a", "b"}:
            return False

        # Verificar si existe transición
        if c not in afd[state]:
            return False  

        state = afd[state][c]

    return state in accepting


if __name__ == "__main__":
    tests = [
        "abbaaa",       
        "aababa",       
        "ababba",       
        "bbbbabbabba", 
        "aa",         
        "baaaab",    
        "aba",         
        "bbb",          
        "abba",         
        "ababa",        
    ]

    print("========== Pruebas con gramática ==========")
    for w in tests:
        print(f"{w:15} → {'ACEPTADA' if derives(w) else 'RECHAZADA'}")

    print("\n========== Pruebas con AFD ==========")
    for w in tests:
        print(f"{w:15} → {'ACEPTADA' if afd_accepts(w) else 'RECHAZADA'}")
