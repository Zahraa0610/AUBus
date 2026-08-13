from PyQt5.QtWidgets import (QWidget, QLabel, QVBoxLayout, QHBoxLayout, 
                             QFrame, QPushButton, QScrollArea, QGraphicsOpacityEffect)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, pyqtSignal
from RatingStars import RatingStars




class NotificationItem(QFrame):
    """Individual notification item"""
    
    # Signals
    accepted = pyqtSignal(str, str)  # (booking_id, sender_email)
    rejected = pyqtSignal(str, str)  # (booking_id, sender_email)
    dismissed = pyqtSignal(str)      # booking_id
    
    def __init__(self, sender_name, sender_rating, sender_email, booking_id):
        super().__init__()
        self.sender_name = sender_name
        self.sender_rating = sender_rating
        self.sender_email = sender_email
        self.booking_id = booking_id
        
        self.is_awaiting = False
        self.is_cancelled = False
        
        self.init_ui()
    
    def init_ui(self):
        # Main layout: the original horizontal layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)
        self.setLayout(main_layout)
        
        # Normal styling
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
        
        self.name_label = QLabel(self.sender_name)
        self.name_label.setFont(QFont("Times New Roman", 16, QFont.Bold))
        self.name_label.setStyleSheet("color: #4b0537; background: transparent; border: none;")
        info_layout.addWidget(self.name_label, alignment=Qt.AlignHCenter)
        
        #Rating stars
        self.rating_stars = RatingStars(self.sender_rating, max_stars=5, star_size=18, color="#d481a1")
        info_layout.addWidget(self.rating_stars, alignment=Qt.AlignHCenter)
        
        main_layout.addLayout(info_layout, stretch=3)
        
        # Right section: Accept and Reject buttons
        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(8)
        
        self.accept_btn = QPushButton("✓ Accept")
        self.accept_btn.setFont(QFont("Times New Roman", 12))
        self.accept_btn.setStyleSheet("""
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
        self.accept_btn.setCursor(Qt.PointingHandCursor)
        self.accept_btn.clicked.connect(self._on_accept)
        self.buttons_layout.addWidget(self.accept_btn)
        
        #Reject button
        self.reject_btn = QPushButton("✗ Reject")
        self.reject_btn.setFont(QFont("Times New Roman", 12))
        self.reject_btn.setStyleSheet("""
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
        self.reject_btn.setCursor(Qt.PointingHandCursor)
        self.reject_btn.clicked.connect(self._on_reject)
        self.buttons_layout.addWidget(self.reject_btn)
        
        # Dismiss button (hidden, replaces accept/reject when cancelled)
        self.dismiss_btn = QPushButton("Dismiss")
        self.dismiss_btn.setFont(QFont("Times New Roman", 11))
        self.dismiss_btn.setStyleSheet("""
            QPushButton {
                background-color: #d9a8ad;
                color: #4b0537;
                border: none;
                border-radius: 8px;
                padding: 8px 15px;
            }
            QPushButton:hover {
                background-color: #c4959a;
                color: white;
            }
        """)
        self.dismiss_btn.setCursor(Qt.PointingHandCursor)
        self.dismiss_btn.clicked.connect(self._on_dismiss)
        self.dismiss_btn.hide()
        self.buttons_layout.addWidget(self.dismiss_btn)
        
        main_layout.addLayout(self.buttons_layout, stretch=2)
        
        # Overlay label for "Awaiting response", it sits on top of everything
        self.overlay_label = QLabel(self)
        self.overlay_label.setAlignment(Qt.AlignCenter)
        self.overlay_label.setFont(QFont("Times New Roman", 13, QFont.Bold))
        self.overlay_label.setStyleSheet("""
            QLabel {
                background-color: rgba(250, 218, 217, 0.85);
                color: #6a4a5a;
                border-radius: 12px;
                padding: 10px;
            }
        """)
        self.overlay_label.hide()
    

    #backup resize in case anything goes wrong because of compatibility with other devices
    def resizeEvent(self, event):
        """Keep overlay sized to match the frame"""
        super().resizeEvent(event)
        if hasattr(self, 'overlay_label'):
            self.overlay_label.setGeometry(0, 0, self.width(), self.height())
    
    #this is to blur the other notifications when a driver accepts a request
    #because we dnt want the driver to be able to accept more than one request before
    #receiving a response form the first one.
    def set_blurred(self, blurred):
        
        if blurred:
            opacity = QGraphicsOpacityEffect()
            opacity.setOpacity(0.4)
            self.setGraphicsEffect(opacity)
            self.setEnabled(False)
        else:
            self.setGraphicsEffect(None)
            self.setEnabled(True)
    
    #this is for the notification the driver accepted and what's
    #displayed while waiting for a response from the passenger
    def set_awaiting(self):
        """This notification is awaiting passenger response - show overlay"""
        self.is_awaiting = True
        
        # Show overlay on top of content
        self.overlay_label.setText("Awaiting passenger response...")
        self.overlay_label.setGeometry(0, 0, self.width(), self.height())
        self.overlay_label.raise_()  # Bring to front
        self.overlay_label.show()
        
        # Change border to dashed
        self.setStyleSheet("""
            QFrame {
                background-color: #fadad9;
                border-radius: 12px;
                border: 2px dashed #d9a8ad;
            }
        """)
    

    #in case of the ride being given to another driver, show dismiss button
    #and show text as strikethrough to indicate that ride was taken
    def set_cancelled(self, reason="Ride given to another driver"):
        """This notification is cancelled - replace content inline"""
        self.is_cancelled = True
        self.is_awaiting = False
        
        # Hide overlay if it was showing
        self.overlay_label.hide()
        
        # Grey out styling
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(220, 200, 200, 0.7);
                border-radius: 12px;
                border: 2px solid #c9b3b3;
            }
        """)
        
        # Change name to show cancelled message with strikethrough
        self.name_label.setText(f"{self.sender_name}'s ride was taken")
        self.name_label.setStyleSheet("""
            color: #7a5a5a; 
            background: transparent; 
            border: none;
            text-decoration: line-through;
        """)
        self.name_label.setFont(QFont("Times New Roman", 13))
        
        # Hide rating stars
        self.rating_stars.hide()
        
        # Hide accept/reject, show dismiss
        self.accept_btn.hide()
        self.reject_btn.hide()
        self.dismiss_btn.show()
    
    def _on_accept(self):
        #called when accept button is clicked
        print(f"Accepted request from {self.sender_name} ({self.sender_email})")
        self.accepted.emit(self.booking_id, self.sender_email)
    
    def _on_reject(self):
        #called when reject button is clicked, and deletes it when ride is cancelled
        #or accepted (in both cases, the button becomes hidden and thus deleted to save memory)
        print(f"Rejected request from {self.sender_name} ({self.sender_email})")
        self.rejected.emit(self.booking_id, self.sender_email)
        self.setParent(None)
        self.deleteLater()
    
    def _on_dismiss(self):
        #called when dismiss button is clicked, deletes the button after it's pressed
        #since we no longer need it.
        print(f"Dismissed notification for {self.sender_name}")
        self.dismissed.emit(self.booking_id)
        self.setParent(None)
        self.deleteLater()


class RideInfoWidget(QFrame):
    """Compact widget showing confirmed ride info - goes in notifications panel"""
    
    def __init__(self, passenger_name, passenger_rating, origin, destination, date, time):
        super().__init__()
        self.passenger_name = passenger_name
        self.passenger_rating = passenger_rating
        self.origin = origin
        self.destination = destination
        self.date = date
        self.time = time
        self.init_ui()
    
    def init_ui(self):
        self.setStyleSheet("""
            QFrame {
                background-color: #f3c3c5;
                border-radius: 15px;
                padding: 15px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        self.setLayout(layout)
        
        # Title
        title = QLabel("Ride Confirmed!")
        title.setFont(QFont("Times New Roman", 14, QFont.Bold))
        title.setContentsMargins(5,5,5,5)
        title.setStyleSheet("color: #4b0537; background: transparent;")
        title.setAlignment(Qt.AlignCenter)
        #layout.addWidget(title)
        
        # Passenger info card
        info_frame = QFrame()
        info_frame.setStyleSheet("background-color: #fadad9; border-radius: 12px; padding: 12px;")
        info_layout = QVBoxLayout(info_frame)
        info_layout.setSpacing(8)
        
        # Name
        name_label = QLabel(self.passenger_name)
        name_label.setFont(QFont("Times New Roman", 16, QFont.Bold))
        name_label.setStyleSheet("color: #4b0537; background: transparent;")
        name_label.setAlignment(Qt.AlignCenter)
        info_layout.addWidget(name_label)
        
        # Rating
        rating_row = QHBoxLayout()
        rating_row.addStretch()
        stars = RatingStars(self.passenger_rating, max_stars=5, star_size=16, color="#d481a1")
        rating_row.addWidget(stars)
        rating_row.addStretch()
        info_layout.addLayout(rating_row)
        
        # Route
        route = QLabel(f"📍 {self.origin} → {self.destination}")
        route.setFont(QFont("Times New Roman", 13))
        route.setStyleSheet("color: #5a3a4a; background: transparent;")
        route.setWordWrap(True)
        route.setAlignment(Qt.AlignCenter)
        info_layout.addWidget(route)
        
        # Date/time
        datetime_label = QLabel(f"📅 {self.date}  •  🕐 {self.time}")
        datetime_label.setFont(QFont("Times New Roman", 12))
        datetime_label.setStyleSheet("color: #5a3a4a; background: transparent;")
        datetime_label.setAlignment(Qt.AlignCenter)
        info_layout.addWidget(datetime_label)
        
        layout.addWidget(info_frame)
        layout.addStretch()


class NotificationsWidget(QWidget):
    
    add_notification_signal = pyqtSignal(str, float, str, str)  # name, rating, email, booking_id
    ride_confirmed_signal = pyqtSignal(str, str, float, str, str, str, str)  # name, email, rating, origin, dest, date, time

    def __init__(self):
        super().__init__()
        self.notifications = []  # List of NotificationItem
        self.notifications_by_id = {}  # booking_id -> NotificationItem
        self.awaiting_booking_id = None  # Which booking is currently awaiting response
        
        # These will be set externally (in the display driver profile code)
        self.on_request_accepted = None  # holds (booking_id, sender_email) for when this widget needs to be contacted by the client or server
        self.on_request_rejected = None  # holds (booking_id, sender_email) 
        
        # Store ride details for confirmed view (has a setter below)
        self.ride_details = {}  # booking_id -> {origin, destination, date, time, passenger_email}
        
        self.init_ui()
        self.add_notification_signal.connect(self.add_notification)
    
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(main_layout)
        
        #contains everything related to the notifications panel
        container = QFrame()
        container.setStyleSheet("QFrame { background-color: #f3c3c5; border-radius: 15px; padding: 4px; }")
        container_layout = QVBoxLayout(container)
        
        title = QLabel("Ride Requests")
        title.setFont(QFont("Times New Roman", 18, QFont.Bold))
        title.setStyleSheet("color: #4b0537; background: transparent;")
        title.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(title)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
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
        
        scroll_widget = QWidget()
        scroll_widget.setStyleSheet("background: transparent;")
        self.notif_layout = QVBoxLayout(scroll_widget)
        self.notif_layout.setSpacing(5)
        self.notif_layout.setContentsMargins(5, 5, 5, 5)
        self.notif_layout.addStretch()
        
        scroll.setWidget(scroll_widget)
        container_layout.addWidget(scroll)
        main_layout.addWidget(container)
        
        self.setMinimumHeight(300)
    
    def add_notification(self, sender_name, sender_rating, sender_email, booking_id):

        #adds a new notifications with the input arguments given
        notif = NotificationItem(sender_name, sender_rating, sender_email, booking_id)
        
        # Connect signals
        notif.accepted.connect(self._handle_accepted)
        notif.rejected.connect(self._handle_rejected)
        notif.dismissed.connect(self._handle_dismissed)
        
        # Add to layout (before stretching it or else layout would get messed up)
        self.notif_layout.insertWidget(self.notif_layout.count() - 1, notif)
        self.notifications.append(notif)
        self.notifications_by_id[booking_id] = notif
        
        # If we're waiting for a response(meaning that awaiting_booking_id != None), blur this new notification
        if self.awaiting_booking_id:
            notif.set_blurred(True)
    
    def set_ride_details(self, booking_id, origin, destination, date, time, passenger_email):

        #Store ride details for a booking (call this when notification arrives with details)
        self.ride_details[booking_id] = {
            'origin': origin,
            'destination': destination,
            'date': date,
            'time': time,
            'passenger_email': passenger_email
        }
        # Also update the notification item if it exists
        if booking_id in self.notifications_by_id:
            notif = self.notifications_by_id[booking_id]
            notif.origin = origin
            notif.destination = destination
            notif.date = date
            notif.time = time
    
    def _handle_accepted(self, booking_id, sender_email):

        #Driver clicked accept on a notification
        notif = self.notifications_by_id.get(booking_id)
        if not notif:
            return
        
        # Set this notification to awaiting state
        notif.set_awaiting()
        self.awaiting_booking_id = booking_id
        
        # Blur ALL other notifications
        for n in self.notifications:
            if n.booking_id != booking_id and not n.is_cancelled:
                n.set_blurred(True)
        
        # Call external handler
        if self.on_request_accepted:
            self.on_request_accepted(booking_id, sender_email)
    
    def _handle_rejected(self, booking_id, sender_email):

        #Driver clicked reject
        if booking_id in self.notifications_by_id:
            del self.notifications_by_id[booking_id]
        self.notifications = [n for n in self.notifications if n.booking_id != booking_id]
        
        if self.on_request_rejected:
            self.on_request_rejected(booking_id, sender_email)
    
    def _handle_dismissed(self, booking_id):

        # if ride got cancelled, the notification should be dismissed
        if booking_id in self.notifications_by_id:
            del self.notifications_by_id[booking_id]
        self.notifications = [n for n in self.notifications if n.booking_id != booking_id]
    
    def handle_ride_confirmed(self, booking_id):
        """Called when passenger confirms this driver, it shows compact ride info and emits a signal"""
        notif = self.notifications_by_id.get(booking_id)
        details = self.ride_details.get(booking_id, {})
        
        if not notif:
            return
        
        # Clear all notifications from the layout
        for n in self.notifications[:]:
            self.notif_layout.removeWidget(n)
            n.setParent(None)
            n.deleteLater()  # Actually delete them
        self.notifications.clear()
        self.notifications_by_id.clear()
        
        
        stretch_item = self.notif_layout.itemAt(self.notif_layout.count() - 1)
        if stretch_item and stretch_item.spacerItem():
            self.notif_layout.removeItem(stretch_item)
        
        # Show compact ride info in the notifications panel
        ride_info = RideInfoWidget(
            notif.sender_name,
            notif.sender_rating,
            details.get('origin', 'Unknown'),
            details.get('destination', 'Unknown'),
            details.get('date', ''),
            details.get('time', '')
        )
        self.notif_layout.addWidget(ride_info)
        
        # Add stretch back at the end
        self.notif_layout.addStretch()
        
        # Emit signal so DisplayDriverProfile can show map+chat on left side
        self.ride_confirmed_signal.emit(
            notif.sender_name,
            notif.sender_email,
            notif.sender_rating,
            details.get('origin', 'Unknown'),
            details.get('destination', 'Unknown'),
            details.get('date', ''),
            details.get('time', '')
        )
        
        self.awaiting_booking_id = None

    def clear_all_notifications(self):

        #clears all notifications
        for n in self.notifications[:]:
            n.deleteLater()
        self.notifications.clear()
        self.notifications_by_id.clear()
        self.awaiting_booking_id = None
