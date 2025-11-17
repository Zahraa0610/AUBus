from PyQt5.QtWidgets import QWidget, QHBoxLayout
from PyQt5.QtGui import QPainter, QColor, QPainterPath
from PyQt5.QtCore import Qt, QPointF


class RatingStars(QWidget):
    """Widget that displays rating as stars (supports partial stars)"""
    
    def __init__(self, rating, max_stars=5, star_size=20, color="#b94c88", parent=None):
        """
        Args:
            rating (float): The rating value (e.g., 4.5)
            max_stars (int): Maximum number of stars to display (default 5)
            star_size (int): Size of each star in pixels
            color (str): Hex color for filled stars
            parent: Parent widget
        """
        super().__init__(parent)
        self.rating = max(0, min(rating, max_stars))  # Clamp between 0 and max_stars
        self.max_stars = max_stars
        self.star_size = star_size
        self.color = QColor(color)
        self.empty_color = QColor("#b38da9")  # Light gray for empty stars
        
        # Calculate widget size
        spacing = 2
        total_width = (star_size * max_stars) + (spacing * (max_stars - 1))
        self.setFixedSize(total_width, star_size)
    
    def set_rating(self, rating):
        """Update the rating and redraw"""
        self.rating = max(0, min(rating, self.max_stars))
        self.update()
    
    def paintEvent(self, event):
        """Draw the stars"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        spacing = 2
        x_position = 0
        
        for i in range(self.max_stars):
            # Calculate how much of this star should be filled
            if self.rating >= i + 1:
                fill_percentage = 1.0  # Completely filled
            elif self.rating > i:
                fill_percentage = self.rating - i  # Partially filled
            else:
                fill_percentage = 0.0  # Empty
            
            self._draw_star(painter, x_position, 0, self.star_size, fill_percentage)
            x_position += self.star_size + spacing
    
    def _draw_star(self, painter, x, y, size, fill_percentage):
        """Draw a single star with given fill percentage"""
        # Create star path
        star_path = self._create_star_path(x, y, size)
        
        # Draw empty star (background)
        painter.setPen(Qt.NoPen)
        painter.setBrush(self.empty_color)
        painter.drawPath(star_path)
        
        # Draw filled portion if needed
        if fill_percentage > 0:
            painter.setClipRect(int(x), int(y), int(size * fill_percentage), int(size))
            painter.setBrush(self.color)
            painter.drawPath(star_path)
            painter.setClipping(False)
    
    def _create_star_path(self, x, y, size):
        """Create a 5-pointed star path"""
        path = QPainterPath()
        
        # Star parameters
        center_x = x + size / 2
        center_y = y + size / 2
        outer_radius = size / 2
        inner_radius = size / 5
        
        # Calculate star points
        points = []
        for i in range(10):
            angle = (i * 36 - 90) * 3.14159 / 180  # Convert to radians, start at top
            if i % 2 == 0:
                # Outer point
                px = center_x + outer_radius * cos(angle)
                py = center_y + outer_radius * sin(angle)
            else:
                # Inner point
                px = center_x + inner_radius * cos(angle)
                py = center_y + inner_radius * sin(angle)
            points.append(QPointF(px, py))
        
        # Create path
        path.moveTo(points[0])
        for point in points[1:]:
            path.lineTo(point)
        path.closeSubpath()
        
        return path


def cos(angle):
    """Helper function for cosine"""
    import math
    return math.cos(angle)


def sin(angle):
    """Helper function for sine"""
    import math
    return math.sin(angle)