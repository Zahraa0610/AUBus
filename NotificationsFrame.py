from PyQt5.QtWidgets import (QWidget, QLabel, QVBoxLayout, QHBoxLayout, 
                             QFrame, QPushButton, QScrollArea)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, pyqtSignal
from RatingStars import RatingStars


class NotificationItem(QFrame):
    # Signals to emit when buttons are clicked
    accepted = pyqtSignal(str)  # Emits sender's email
    rejected = pyqtSignal(str)  # Emits sender's email
    
    def __init__(self, sender_name, sender_rating, sender_email):
        super().__init__()
        self.sender_name = sender_name
        self.sender_rating = sender_rating
        self.sender_email = sender_email
        self.init_ui()
    
    def init_ui(self):
        # Main layout for the notification item
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)
        self.setLayout(main_layout)
        
        # Styling for the notification frame
        self.setStyleSheet("""
            QFrame {
                background-color: #fadad9;
                border-radius: 12px;
                border: 2px solid #f3c3c5;
            }
            QFrame:hover {
                background-color: #f3c3c5;
                border: 2px solid #e0959c;
            }
        """)
        
        # Left section: Name and Rating
        info_layout = QVBoxLayout()
        info_layout.setSpacing(5)
        
        # Sender name
        name_label = QLabel(self.sender_name)
        name_label.setFont(QFont("Times New Roman", 16, QFont.Bold))
        name_label.setStyleSheet("color: #4b0537; background: transparent; border: none;")
        info_layout.addWidget(name_label, alignment=Qt.AlignHCenter)
        
        # Rating display
        rating_stars=RatingStars(self.sender_rating, max_stars=5, star_size=18, color="#d481a1")
        info_layout.addWidget(rating_stars, alignment=Qt.AlignHCenter)
        
        main_layout.addLayout(info_layout, stretch=3)
        
        # Right section: Accept and Reject buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)
        
        # Accept button
        accept_btn = QPushButton("✓ Accept")
        accept_btn.setFont(QFont("Times New Roman", 12))
        accept_btn.setStyleSheet("""
            QPushButton {
                background-color: #e0959c;
                color: #4b0537;
                border: none;
                border-radius: 8px;
                padding: 8px 15px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #d481a1;
                color: white;
            }
            QPushButton:pressed {
                background-color: #c06a8a;
            }
        """)
        accept_btn.setCursor(Qt.PointingHandCursor)
        accept_btn.clicked.connect(self.on_accept)
        buttons_layout.addWidget(accept_btn)
        
        # Reject button
        reject_btn = QPushButton("✗ Reject")
        reject_btn.setFont(QFont("Times New Roman", 12))
        reject_btn.setStyleSheet("""
            QPushButton {
                background-color: #fde9df;
                color: #4b0537;
                border: none;
                border-radius: 8px;
                padding: 8px 15px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #d481a1;
                color: white;
            }
            QPushButton:pressed {
                background-color: #e0959c;
            }
        """)
        reject_btn.setCursor(Qt.PointingHandCursor)
        reject_btn.clicked.connect(self.on_reject)
        buttons_layout.addWidget(reject_btn)
        
        main_layout.addLayout(buttons_layout, stretch=2)
    
    def on_accept(self):
        """Called when accept button is clicked"""
        print(f"Accepted request from {self.sender_name} ({self.sender_email})")
        self.accepted.emit(self.sender_email)
        # Remove this notification from view
        self.setParent(None)
        self.deleteLater()
    
    def on_reject(self):
        """Called when reject button is clicked"""
        print(f"Rejected request from {self.sender_name} ({self.sender_email})")
        self.rejected.emit(self.sender_email)
        # Remove this notification from view
        self.setParent(None)
        self.deleteLater()


class NotificationsWidget(QWidget):
    
    def __init__(self):
        super().__init__()
        self.notifications = []
        self.init_ui()
    
    def init_ui(self):
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.setLayout(main_layout)
        
        # Container frame with pink aesthetic
        container_frame = QFrame()
        container_frame.setStyleSheet("""
            QFrame {
                background-color: #f3c3c5;
                border-radius: 15px;
                padding: 4px;
            }
        """)
        container_layout = QVBoxLayout()
        container_frame.setLayout(container_layout)
        
        # Title
        title_label = QLabel("Ride Requests 🚗")
        title_label.setFont(QFont("Times New Roman", 18, QFont.Bold))
        title_label.setStyleSheet("color: #4b0537; background: transparent;")
        title_label.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(title_label)
        
        # Scroll area for notifications
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background-color: #fadad9;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #e0959c;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #d481a1;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # Container widget for scroll area
        scroll_widget = QWidget()
        scroll_widget.setStyleSheet("background: transparent;")
        self.notifications_layout = QVBoxLayout()
        self.notifications_layout.setSpacing(5)
        self.notifications_layout.setContentsMargins(5, 5, 5, 5)
        scroll_widget.setLayout(self.notifications_layout)
        
        # Add stretch at the end to push notifications to the top
        self.notifications_layout.addStretch()
        
        scroll_area.setWidget(scroll_widget)
        container_layout.addWidget(scroll_area)
        
        main_layout.addWidget(container_frame)
        
        # Set minimum height for the widget
        self.setMinimumHeight(300)
    
    def add_notification(self, sender_name, sender_rating, sender_email):
        """
        Add a new notification to the list.
        
        Args:
            sender_name (str): Name of the person sending the request
            sender_rating (float): Their rating out of 5
            sender_email (str): Their email address
        """
        notification = NotificationItem(sender_name, sender_rating, sender_email)
        
        # Connect signals to handle accept/reject
        notification.accepted.connect(self.on_request_accepted)
        notification.rejected.connect(self.on_request_rejected)
        
        # Add to layout (before the stretch)
        self.notifications_layout.insertWidget(
            self.notifications_layout.count() - 1, 
            notification
        )
        self.notifications.append(notification)
    
    def on_request_accepted(self, sender_email):
        """
        Called when a request is accepted.
        Override this or connect to it to handle the acceptance logic.
        """
        print(f"Request accepted for: {sender_email}")
        # Add your database update logic here
        # e.g., self.client.accept_ride_request(sender_email)
    
    def on_request_rejected(self, sender_email):
        """
        Called when a request is rejected.
        Override this or connect to it to handle the rejection logic.
        """
        print(f"Request rejected for: {sender_email}")
        # Add your database update logic here
        # e.g., self.client.reject_ride_request(sender_email)
    
    def clear_all_notifications(self):
        """Remove all notifications from the widget"""
        for notification in self.notifications[:]:
            notification.setParent(None)
            notification.deleteLater()
        self.notifications.clear()


# Example usage for testing
if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication, QHBoxLayout
    import sys
    
    app = QApplication(sys.argv)
    
    # Create a test window with the notifications widget
    test_window = QWidget()
    test_layout = QHBoxLayout()
    test_window.setLayout(test_layout)
    
    notifications = NotificationsWidget()
    
    # Add some sample notifications
    notifications.add_notification("Lina Haidar", 4.8, "lh44@mail.aub.edu")
    notifications.add_notification("Karim Ch.", 3.9, "kc22@mail.aub.edu")
    notifications.add_notification("Sara Mahmoud", 4.5, "sm99@mail.aub.edu")
    notifications.add_notification("Omar Hassan", 4.2, "oh77@mail.aub.edu")
    notifications.add_notification("Nour Ali", 4.9, "na55@mail.aub.edu")
    
    test_layout.addWidget(notifications)
    
    test_window.setWindowTitle("Notifications Test")
    test_window.setMinimumSize(500, 600)
    test_window.show()
    
    sys.exit(app.exec_())