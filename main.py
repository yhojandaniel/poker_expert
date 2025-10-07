from ui.expert_window import PokerExpertWindow
from PyQt6.QtWidgets import QApplication
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PokerExpertWindow()
    window.show()
    sys.exit(app.exec())