# 🃏 Sistema Experto de Decisiones en Poker 6-Max

**Sistema experto educativo para análisis de decisiones pre-flop en Texas Hold'em 6-Max**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyQt6](https://img.shields.io/badge/PyQt6-6.7.1-orange)
![License](https://img.shields.io/badge/License-UNHEVAL-green)

---

## 🎯 Objetivo

Este proyecto implementa un **sistema experto educativo** que ayuda a los jugadores de poker a tomar decisiones óptimas en la fase pre-flop del Texas Hold'em en mesas de 6 jugadores (6-max). 

**Características clave:**
- **100% ético**: No captura pantallas ni se integra con salas de poker
- **Basado en GTO**: Estrategia óptima según charts profesionales
- **Explicaciones contextuales**: Justifica cada recomendación en lenguaje natural
- **Interfaz intuitiva**: Nombres completos de posiciones para mejor usabilidad

---

## 📋 Especificaciones Técnicas

### Arquitectura
- **Frontend**: PyQt6 (interfaz gráfica de escritorio)
- **Backend**: Python puro (motor de decisión y explicación)
- **Datos**: JSON (tablas GTO pre-flop y mensajes explicativos)
- **Patrón**: Sistema experto con separación clara entre presentación y lógica

### Posiciones Soportadas (6-Max)
| Posición | Abreviatura | Descripción |
|----------|-------------|-------------|
| Under the Gun | UTG | Primer jugador después de las ciegas |
| Middle Position | MP | Segundo jugador (rango ampliado) |
| Cut-off | CO | Tercer jugador |
| Button | BTN | Cuarto jugador (dealer) |
| Small Blind | SB | Quinto jugador |
| Big Blind | BB | Sexto jugador |

### Acciones Soportadas
- **RAISE**: Abrir o subir el bote
- **CALL**: Igualar una apuesta
- **3BET**: Subir una subida previa
- **4BET**: Subir un 3-bet
- **FOLD**: Abandonar la mano (implícito por defecto)

---

## 🚀 Instalación y Ejecución

### Requisitos del Sistema
- **Python 3.8+**
- **Sistema operativo**: Windows, Linux o macOS

### Pasos de Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tuusuario/poker-expert.git
cd poker-expert

# 2. Crear entorno virtual (recomendado)
python -m venv venv
# O puedes usar
python3 -m venv venv


# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Ejecutar la aplicación
python main.py
# o puedes usar
python3 main.py