from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, 
    QLineEdit, QTextEdit, QPushButton, QFrame
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, pyqtSignal


class EditProfileWindow(QWidget):
    """Window for editing driver profile information"""
    
    profile_updated = pyqtSignal()  # Signal to notify parent that profile was updated
    
    def __init__(self, client, email, current_first_name, current_last_name, current_about_me, parent=None):
        super().__init__()
        
        self.client = client
        self.email = email
        self.current_first_name = current_first_name
        self.current_last_name = current_last_name
        self.current_about_me = current_about_me
        
        self.setWindowTitle("Edit Profile")
        #self.setFixedSize(500, 600)
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(main_layout)
        
        # Background frame
        self.background_frame = QFrame()
        self.background_frame.setStyleSheet("""
            QFrame {
                background-color: #fde9df;
            }
        """)
        background_layout = QVBoxLayout()
        background_layout.setContentsMargins(30, 30, 30, 30)
        background_layout.setSpacing(20)
        self.background_frame.setLayout(background_layout)
        main_layout.addWidget(self.background_frame)
        
        # Title
        title_label = QLabel("Edit Your Profile")
        title_label.setFont(QFont("Times New Roman", 24, QFont.Bold))
        title_label.setStyleSheet("color: #4b0537;")
        title_label.setAlignment(Qt.AlignCenter)
        background_layout.addWidget(title_label)
        
        # Content frame
        content_frame = QFrame()
        content_frame.setStyleSheet("""
            QFrame {
                background-color: #f3c3c5;
                border-radius: 20px;
                padding: 10px;
            }
        """)
        content_layout = QVBoxLayout()
        content_layout.setSpacing(5)
        content_frame.setLayout(content_layout)
        background_layout.addWidget(content_frame)
        
        # First Name
        first_name_label = QLabel("First Name:")
        first_name_label.setFont(QFont("Times New Roman", 14, QFont.Bold))
        first_name_label.setStyleSheet("color: #4b0537; background: transparent;")
        content_layout.addWidget(first_name_label)
        
        self.first_name_input = QLineEdit()
        self.first_name_input.setText(current_first_name)
        self.first_name_input.setFont(QFont("Times New Roman", 12))
        self.first_name_input.setStyleSheet("""
            QLineEdit {
                background-color: #fadad9;
                border: 2px solid #e0959c;
                border-radius: 10px;
                padding: 10px;
                color: #4b0537;
            }
            QLineEdit:focus {
                border: 2px solid #d481a1;
            }
        """)
        content_layout.addWidget(self.first_name_input)
        
        # Last Name
        last_name_label = QLabel("Last Name:")
        last_name_label.setFont(QFont("Times New Roman", 14, QFont.Bold))
        last_name_label.setStyleSheet("color: #4b0537; background: transparent;")
        content_layout.addWidget(last_name_label)
        
        self.last_name_input = QLineEdit()
        self.last_name_input.setText(current_last_name)
        self.last_name_input.setFont(QFont("Times New Roman", 12))
        self.last_name_input.setStyleSheet("""
            QLineEdit {
                background-color: #fadad9;
                border: 2px solid #e0959c;
                border-radius: 10px;
                padding: 10px;
                color: #4b0537;
            }
            QLineEdit:focus {
                border: 2px solid #d481a1;
            }
        """)
        content_layout.addWidget(self.last_name_input)
        
        # About Me
        about_me_label = QLabel("About Me:")
        about_me_label.setFont(QFont("Times New Roman", 14, QFont.Bold))
        about_me_label.setStyleSheet("color: #4b0537; background: transparent;")
        content_layout.addWidget(about_me_label)
        
        self.about_me_input = QTextEdit()
        self.about_me_input.setPlainText(current_about_me)
        self.about_me_input.setFont(QFont("Times New Roman", 12))
        self.about_me_input.setStyleSheet("""
            QTextEdit {
                background-color: #fadad9;
                border: 2px solid #e0959c;
                border-radius: 10px;
                padding: 10px;
                color: #4b0537;
            }
            QTextEdit:focus {
                border: 2px solid #d481a1;
            }
        """)
        self.about_me_input.setMinimumHeight(120)
        content_layout.addWidget(self.about_me_input)
        
        # Buttons row
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        # Cancel button
        cancel_button = QPushButton("Cancel")
        cancel_button.setFont(QFont("Times New Roman", 12, QFont.Bold))
        cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #e0959c;
                color: #4b0537;
                border: none;
                border-radius: 12px;
                padding: 12px 25px;
            }
            QPushButton:hover {
                background-color: #d481a1;
                color: white;
            }
            QPushButton:pressed {
                background-color: #c06a8a;
            }
        """)
        cancel_button.clicked.connect(self.close)
        buttons_layout.addWidget(cancel_button)
        
        # Confirm button
        confirm_button = QPushButton("Confirm Changes")
        confirm_button.setFont(QFont("Times New Roman", 12, QFont.Bold))
        confirm_button.setStyleSheet("""
            QPushButton {
                background-color: #d481a1;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 12px 25px;
            }
            QPushButton:hover {
                background-color: #c06a8a;
            }
            QPushButton:pressed {
                background-color: #a85a7a;
            }
        """)
        confirm_button.clicked.connect(self.save_changes)
        buttons_layout.addWidget(confirm_button)
        
        background_layout.addLayout(buttons_layout)
        
        # Status label
        self.status_label = QLabel("")
        self.status_label.setFont(QFont("Times New Roman", 11))
        self.status_label.setStyleSheet("color: #4b0537;")
        self.status_label.setAlignment(Qt.AlignCenter)
        background_layout.addWidget(self.status_label)
        

    
    def save_changes(self):
        """Save the profile changes to the database"""
        new_first_name = self.first_name_input.text().strip()
        new_last_name = self.last_name_input.text().strip()
        new_about_me = self.about_me_input.toPlainText().strip()
        
        # Validation
        if not new_first_name or not new_last_name:
            self.status_label.setText("Name fields cannot be empty!")
            self.status_label.setStyleSheet("color: #c65c69;")
            return
        
        # Send update request to server
        try:
            self.client.update_profile(
                self.email,
                new_first_name,
                new_last_name,
                new_about_me
            )
            
            self.status_label.setText("Profile updated successfully!")
            self.status_label.setStyleSheet("color: #4b8537;")
            
            # Emit signal to parent to refresh the profile display
            self.profile_updated.emit()
            
            # Close window after short delay
            from PyQt5.QtCore import QTimer
            QTimer.singleShot(1000, self.close)
            
        except Exception as e:
            self.status_label.setText(f"Error: {str(e)}")
            self.status_label.setStyleSheet("color: #c65c69;")