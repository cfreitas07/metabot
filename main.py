"""
MetaBOT - Main Entry Point
"""
import sys
from PyQt6.QtWidgets import QApplication
from app.main_window import MainWindow


def main():
    """Initialize and run the application."""
    app = QApplication(sys.argv)
    app.setApplicationName("MetaBOT")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

