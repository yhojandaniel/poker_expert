from .gto_loader import GTO_RANGES

_POSITIONS_6MAX = ["UTG", "MP", "HJ", "CO", "BTN", "SB", "BB"]

# Obtienes las posiciones que actúan antes que el jugador
def _get_positions_before(my_position: str) -> list:

    try:
        idx = _POSITIONS_6MAX.index(my_position)
        return _POSITIONS_6MAX[:idx]
    except ValueError:
        raise ValueError(f"Posición inválida: {my_position}")

# Escenario cuando el jugador abre la acción
def _infer_scenario_open(my_position: str) -> str:

    return my_position

# Escenario de defensa contra un open previo
def _infer_scenario_vs_open(my_position: str, villain_actions: dict) -> str:

    opener = next((pos for pos, act in villain_actions.items() if act == "RAISE"), None)
    return f"{my_position}_vs_{opener}_open" if opener else _infer_scenario_open(my_position)

# Escenario de defensa contra un 3-bet previo
def _infer_scenario_vs_3bet(my_position: str, villain_actions: dict) -> str:

    three_better = next((pos for pos, act in villain_actions.items() if act == "3BET"), None)
    if three_better:
        return f"{my_position}_vs_{three_better}_3bet"
    return _infer_scenario_vs_open(my_position, villain_actions)

# Inferir escenario GTO (función principal)
def infer_scenario(my_position: str, villain_actions: dict) -> str:

    positions_before = _get_positions_before(my_position)
    normalized = {pos: villain_actions.get(pos, "NONE") for pos in positions_before}
    relevant = {p: a for p, a in normalized.items() if a not in ("NONE", "FOLD")}
    
    # Si no hay acciones previas, el jugador abre
    if any(a == "3BET" for a in relevant.values()):
        return _infer_scenario_vs_3bet(my_position, normalized)
    
    # Si hay un open previo, el jugador defiende contra ese open
    if any(a == "RAISE" for a in relevant.values()):
        return _infer_scenario_vs_open(my_position, normalized)
    return _infer_scenario_open(my_position)

# Recomendar acción basada en escenario y mano
def recommend_action(my_position: str, hand: str, villain_actions: dict) -> str:

    # Inferir el escenario actual
    scenario = infer_scenario(my_position, villain_actions)
    # Buscar la acción recomendada en los rangos GTO
    for cat in ["open", "vs_open", "vs_3bet"]:
        # Verificar si el escenario existe en la categoría
        if scenario in GTO_RANGES.get(cat, {}):
            return GTO_RANGES[cat][scenario].get(hand, "FOLD")
    # Si no se encuentra el escenario, retornar FOLD por defecto
    return GTO_RANGES["open"].get(my_position, {}).get(hand, "FOLD")