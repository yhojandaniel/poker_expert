"""
Módulo para cargar las tablas GTO desde archivos JSON.
Proporciona acceso global a los rangos pre-flop para 6-max.
"""

import json
from pathlib import Path

# Carga los datos al importar el módulo
_DATA_PATH = Path(__file__).parent.parent / "data" / "gto_ranges_6max.json"
with open(_DATA_PATH, "r", encoding="utf-8") as f:
    GTO_RANGES = json.load(f)