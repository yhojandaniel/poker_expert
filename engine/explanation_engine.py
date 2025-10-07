import json
from pathlib import Path

# Cargar explicaciones desde archivo JSON
_EXPLANATIONS_PATH = Path(__file__).parent.parent / "data" / "explanations.json"
with open(_EXPLANATIONS_PATH, "r", encoding="utf-8") as f:
    _EXPLANATIONS = json.load(f)

# Construir clave para buscar explicación específica
def _build_explanation_key(my_position: str, hand: str, action: str, scenario: str) -> str:

    if "_vs_" in scenario:
        aggressor = scenario.split("_vs_")[1].replace("_open", "").replace("_3bet", "")
        return f"{my_position}_{hand}_{action}_vs_{aggressor}"
    return f"{my_position}_{hand}_{action}"

# Generar explicación en lenguaje natural
def generate_explanation(my_position: str, hand: str, action: str, scenario: str) -> str:

    key = _build_explanation_key(my_position, hand, action, scenario) if action != "FOLD" else f"{my_position}_{hand}_FOLD"
    default = f"Esta mano no cumple criterios mínimos desde {my_position}." if action == "FOLD" else "Recomendación GTO 6-max."
    return _EXPLANATIONS.get(key, default)