from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox, QFrame
)
from PyQt6.QtCore import Qt
from engine.decision_engine import recommend_action, infer_scenario
from engine.explanation_engine import generate_explanation

# Mapeo: nombre_completo → abreviatura_interna
_POSITION_DISPLAY_TO_CODE = {
    "Under the Gun": "UTG",
    "Middle Position": "MP", 
    "Hijack": "HJ",
    "Cut-off": "CO",
    "Button": "BTN",
    "Small Blind": "SB",
    "Big Blind": "BB"
}

# Mapeo inverso: abreviatura_interna → nombre_completo
_POSITION_CODE_TO_DISPLAY = {v: k for k, v in _POSITION_DISPLAY_TO_CODE.items()}

_POSITIONS_6MAX = ["UTG", "MP", "HJ", "CO", "BTN", "SB", "BB"]

class PokerExpertWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema Experto Poker 6-Max")
        self.setGeometry(100, 100, 650, 500)
        
        # Widgets principales
        self.position_combo = QComboBox()
        self.hand_input = QLineEdit()
        self.analyze_button = QPushButton("Analizar")
        self.reset_button = QPushButton("Nueva Mesa")
        self.action_label = QLabel("Acción: —")
        self.explanation_label = QLabel("Explicación: —")
        
        # Referencia al contenedor de rivales
        self._villain_container = None
        self.villain_widgets = {}  # {posición: QComboBox}
        
        self._setup_ui()
        self._populate_positions()
        self._on_position_changed()  # Inicializar rivales
        
        self.position_combo.currentTextChanged.connect(self._on_position_changed)
        self.analyze_button.clicked.connect(self._analyze)
        self.reset_button.clicked.connect(self._reset_ui)

    def _setup_ui(self):
        central = QWidget()
        self.main_layout = QVBoxLayout(central)
        
        # Entrada principal
        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel("Tu posición:"))
        input_layout.addWidget(self.position_combo)
        input_layout.addWidget(QLabel("Tus cartas:"))
        input_layout.addWidget(self.hand_input)
        self.main_layout.addLayout(input_layout)
        
        # Separador
        self.main_layout.addWidget(QFrame(frameShape=QFrame.Shape.HLine))
        
        # Contenedor para rivales (se reemplazará dinámicamente)
        self.villain_section_label = QLabel("Acciones de rivales antes de ti:")
        self.main_layout.addWidget(self.villain_section_label)
        
        # Botones
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.analyze_button)
        button_layout.addWidget(self.reset_button)
        button_layout.addStretch()
        self.main_layout.addLayout(button_layout)
        
        # Separador
        self.main_layout.addWidget(QFrame(frameShape=QFrame.Shape.HLine))
        
        # Resultados
        self.main_layout.addWidget(self.action_label)
        self.main_layout.addWidget(self.explanation_label)
        
        self.setCentralWidget(central)

    def _populate_positions(self):
        self.position_combo.addItems(_POSITIONS_6MAX)

    def _on_position_changed(self):
        """Actualiza el contenedor de rivales según la posición seleccionada."""
        # Eliminar contenedor anterior si existe
        if self._villain_container is not None:
            self._villain_container.deleteLater()
            self._villain_container = None
        
        # Crear nuevo contenedor
        self._villain_container = QWidget()
        container_layout = QVBoxLayout(self._villain_container)
        self.villain_widgets.clear()
        
        # Obtener posiciones antes
        my_pos = self.position_combo.currentText()
        try:
            my_idx = _POSITIONS_6MAX.index(my_pos)
            positions_before = _POSITIONS_6MAX[:my_idx]
        except ValueError:
            positions_before = []
        
        if not positions_before:
            container_layout.addWidget(QLabel("(Ningún rival actúa antes de ti)"))
        else:
            # Crear filas de rivales (2 por fila)
            row_layout = QHBoxLayout()
            for i, pos in enumerate(positions_before):
                if i > 0 and i % 2 == 0:
                    container_layout.addLayout(row_layout)
                    row_layout = QHBoxLayout()
                
                combo = QComboBox()
                combo.addItems(["FOLD", "CALL", "RAISE", "3BET"])
                combo.setCurrentText("FOLD")
                
                row_layout.addWidget(QLabel(f"{pos}:"))
                row_layout.addWidget(combo)
                self.villain_widgets[pos] = combo
            
            container_layout.addLayout(row_layout)
        
        # Insertar el nuevo contenedor en la posición correcta
        # (después del label "Acciones de rivales...")
        insert_index = self.main_layout.indexOf(self.villain_section_label) + 1
        self.main_layout.insertWidget(insert_index, self._villain_container)

    def _analyze(self):
        """Ejecuta el motor de inferencia y muestra resultados."""
        my_position = self.position_combo.currentText()
        hand = self.hand_input.text().strip().upper()
        
        if not hand:
            self.action_label.setText("Error!: Ingresa tus cartas")
            self.explanation_label.setText("")
            return
        
        # Construir diccionario de acciones rivales
        villain_actions = {}
        for pos, combo in self.villain_widgets.items():
            villain_actions[pos] = combo.currentText()
        
        try:
            scenario = infer_scenario(my_position, villain_actions)
            action = recommend_action(my_position, hand, villain_actions)
            explanation = generate_explanation(my_position, hand, action, scenario)
            
            self.action_label.setText(f"Acción: <b>{action}</b>")
            self.action_label.setTextFormat(Qt.TextFormat.RichText)
            self.explanation_label.setText(f"ℹ️ {explanation}")
            
        except Exception as e:
            self.action_label.setText(f"Error!: {str(e)}")
            self.explanation_label.setText("")

    def _reset_ui(self):
        """Restablece toda la interfaz para una nueva mesa."""
        self.position_combo.setCurrentText("UTG")
        self.hand_input.clear()
        self.action_label.setText("Acción: —")
        self.explanation_label.setText("Explicación: —")
        # Los rivales se resetean automáticamente al cambiar a BB