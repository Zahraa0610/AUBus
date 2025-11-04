from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QScrollArea, QFrame
)
import sys


class ScrollableWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Scrollable Example")
        self.setGeometry(100, 100, 400, 300)

        # --- Create the main layout ---
        main_layout = QVBoxLayout(self)

        # --- Create a scroll area ---
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)  # important!

        # --- Create a container widget for the scroll area ---
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        # Add a lot of content
        for i in range(50):
            label = QLabel(f"This is line {i+1}")
            scroll_layout.addWidget(label)

        # Put the content inside the scroll area
        scroll.setWidget(scroll_content)

        # Add the scroll area to the main layout
        main_layout.addWidget(scroll)


# Run the application
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ScrollableWindow()
    window.show()
    sys.exit(app.exec_())
