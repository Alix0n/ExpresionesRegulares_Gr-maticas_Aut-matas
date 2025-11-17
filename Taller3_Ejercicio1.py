from typing import Set, FrozenSet

EPS = ''  # epsilon

# Definición del AFN-ε según el ejercicio

nfa = {
    'q0': { EPS: {'q2'}, '0': {'q1'}, '1': {'q0'} },
    'q1': { EPS: set(),      '0': {'q2'}, '1': {'q0'} },
    'q2': { EPS: set(),      '0': {'q2'}, '1': {'q1'} },
}

alphabet = {'0', '1'}
start_state = 'q0'
final_states = {'q2'}

def epsilon_closure(states_set: Set[str], transitions) -> Set[str]:
    stack = list(states_set)
    closure = set(states_set)
    while stack:
        s = stack.pop()
        for t in transitions.get(s, {}).get(EPS, set()):
            if t not in closure:
                closure.add(t)
                stack.append(t)
    return closure


def nfa_move(states_set: Set[str], symbol: str, transitions) -> Set[str]:
    result = set()
    for s in states_set:
        result |= transitions.get(s, {}).get(symbol, set())
    return result

# Simulación del AFN con ε

def accepts_nfa_epsilon(transitions, start, finals, input_str: str) -> bool:
    current = epsilon_closure({start}, transitions)
    for ch in input_str:
        current = epsilon_closure(nfa_move(current, ch, transitions), transitions)
        if not current:
            break
    return bool(current & finals)

# Conversión del AFN-ε a AFD

def nfa_to_dfa(nfa_transitions, start: str, alphabet):
    dfa_trans = {}

    start_cl = frozenset(epsilon_closure({start}, nfa_transitions))
    pending = [start_cl]

    dfa_trans[start_cl] = {}

    while pending:
        T = pending.pop()

        for a in alphabet:
            move_res = nfa_move(set(T), a, nfa_transitions)
            U = frozenset(epsilon_closure(move_res, nfa_transitions))
            dfa_trans.setdefault(T, {})[a] = U

            if U not in dfa_trans:
                dfa_trans[U] = {}
                pending.append(U)

    # Estados finales del AFD → conjuntos que contienen q2
    dfa_finals = {st for st in dfa_trans.keys() if set(st) & final_states}

    return dfa_trans, start_cl, dfa_finals


# Simulación del AFD 

def accepts_dfa(dfa_trans, start, finals, input_str: str) -> bool:
    current = start
    for ch in input_str:
        current = dfa_trans.get(current, {}).get(ch, frozenset())
    return current in finals

# Se construye el AFD
dfa_trans, dfa_start, dfa_finals = nfa_to_dfa(nfa, start_state, alphabet)


def pretty(s: FrozenSet[str]) -> str:
    return '{' + ",".join(sorted(s)) + '}'

# tabla del AFD

print("\n========== TABLA DEL AFD ==========\n")
for state, trans in dfa_trans.items():
    print(f"Estado {pretty(state)}:")
    for a in alphabet:
        print(f"   con '{a}'  →  {pretty(trans[a])}")
    print()

print("Estado inicial del AFD:", pretty(dfa_start))
print("Estados finales del AFD:", [pretty(s) for s in dfa_finals])

# Validar cadenas del enunciado

test_strings = [
    "01", "111", "0011", "11111000000", "1011111100011",
    "001", "1001", "10101001", "01010100101001"
]

print("\n========== VALIDACIÓN DE CADENAS ==========\n")
print(f"{'Cadena':<20}{'AFN-ε':<10}{'AFD':<10}")
print("-" * 40)

for s in test_strings:
    res_nfa = "Aceptada" if accepts_nfa_epsilon(nfa, start_state, final_states, s) else "Rechazada"
    res_dfa = "Aceptada" if accepts_dfa(dfa_trans, dfa_start, dfa_finals, s) else "Rechazada"
    print(f"{s:<20}{str(res_nfa):<10}{str(res_dfa):<10}")
