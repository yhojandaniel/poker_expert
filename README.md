# 🃏 Sistema Experto de Decisiones en Poker 6-Max

**Sistema experto educativo para an&aacute;lisis de decisiones pre-flop en Texas Hold'em 6-Max**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyQt6](https://img.shields.io/badge/PyQt6-6.7.1-orange)
![License](https://img.shields.io/badge/License-UNHEVAL-green)

---

## 👥 Integrantes del Proyecto

**Curso:** Sistemas Expertos  
**Ciclo:** 2025-2  
**Instituci&oacute;n:** Universidad Nacional Hermilio Valdiz&aacute;n - <mark>UNHEVAL</mark>    
**Facultad:** Facultad de Ingenier&iacute;a Industrial, de Sistemas y Mecatr&oacute;nica - <mark>FIISMEC</mark>  
<mark style="background-color: #006400ff; color: white;">**Ingeniero/a a cargo del curso:** Dra. In&eacute;s Jes&uacute;s Tolentino</mark>

### Equipo de Desarrollo

- **Jara Eugenio, Yhojan Daniel** - Desarrollador en frameworks de Python
- **Leon Laurencio, Christian Imanol** - Desarrollador en frameworks de Python
- **Sotomayor Salas, Luigui Joan** - Desarrollador e Investigador del GTO (pre-flop)
- **Caldas Bahamonde, Arturo Jes&uacute;s** - Desarrollador y Estratega de Poker

---

## 🎯 Objetivo

Este proyecto implementa un **sistema experto educativo** que ayuda a los jugadores de poker a tomar decisiones &oacute;ptimas en la fase pre-flop del Texas Hold'em en mesas de 6 jugadores (6-max). 

**Caracter&iacute;sticas clave:**
- **100% &eacute;tico**: No captura pantallas ni se integra con salas de poker
- **Basado en GTO**: Estrategia &oacute;ptima seg&uacute;n charts profesionales
- **Explicaciones contextuales**: Justifica cada recomendaci&oacute;n en lenguaje natural
- **Interfaz intuitiva**: Nombres completos de posiciones para mejor usabilidad

---

## 📋 Especificaciones T&eacute;cnicas

### Arquitectura
- **Frontend**: PyQt6 (interfaz gráfica de escritorio)
- **Backend**: Python puro (motor de decisión y explicación)
- **Datos**: JSON (tablas GTO pre-flop y mensajes explicativos)
- **Patr&oacute;n**: Sistema experto con separación clara entre presentación y lógica

### Posiciones Soportadas (6-Max)
| Posici&oacute;n | Abreviatura | Descripci&oacute;n |
|----------|-------------|-------------|
| Under the Gun | UTG | Primer jugador despu&eacute;s de las ciegas |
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
- **FOLD**: Abandonar la mano (impl&iacute;cito por defecto)

---

## 🚀 Instalaci&oacute;n y Ejecuci&oacute;n

### Requisitos del Sistema
- **Python 3.8+**
- **Sistema operativo**: Windows, Linux o macOS

### Pasos de Instalaci&oacute;n

```bash
# 1. Clonar el repositorio
git clone https://github.com/tuusuario/poker_expert.git
cd poker_expert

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