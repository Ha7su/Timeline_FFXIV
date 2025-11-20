# timeline.py
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QRect, QPoint
from PySide6.QtGui import QPainter, QColor, QPen, QBrush, QFont, QPainterPath

class TimelineCanvas(QWidget):
    def __init__(self, duration=1200, parent=None):
        super().__init__(parent)
        self.duration = duration  # Total duration in seconds
        self.pixels_per_second = 5  # Scale factor
        self.row_height = 40
        self.header_height = 60
        self.left_margin = 150
        self.players = []
        self.markers = []  # List of markers
        self.selected_player_idx = None
        self.selected_ability_idx = None
        
        # For middle-click dragging
        self.dragging = False
        self.last_drag_pos = None
        
        self.setMinimumSize(self.left_margin + self.duration * self.pixels_per_second, 600)
        self.setMouseTracking(True)

        # Funcao de zoom
        self.min_pixels_per_second = 1
        self.max_pixels_per_second = 20

        # For dragging and selecting abilities
        self.dragging_ability = False
        self.selected_ability = None
        self.selected_ability_use_index = None
        self.selected_player_idx = None
        self.drag_start_time = None

        self.selected_ability = None
        self.selected_ability_use_index = None
        self.selected_player_idx = None

        self.setFocusPolicy(Qt.StrongFocus)

        # For selecting abilities
        self.selected_ability = None
        self.selected_ability_use_index = None

    def add_player(self, player):
        self.players.append(player)
        self.update_size()
        self.update()
    
    def add_marker(self, marker):
        self.markers.append(marker)
        self.update()
    
    def remove_marker(self, time):
        """Remove marker closest to the given time"""
        min_dist = float('inf')
        closest_marker = None
        for marker in self.markers:
            dist = abs(marker.time - time)
            if dist < min_dist and dist < 2:  # Within 2 seconds
                min_dist = dist
                closest_marker = marker
        
        if closest_marker:
            self.markers.remove(closest_marker)
            self.update()
    
    def update_size(self):
        height = self.header_height + len(self.players) * self.row_height + 100
        for player in self.players:
            height += len(player.abilities) * 30
        width = self.left_margin + self.duration * self.pixels_per_second
        self.setMinimumSize(width, height)
    
    def time_to_x(self, time):
        return self.left_margin + time * self.pixels_per_second
    
    def x_to_time(self, x):
        return (x - self.left_margin) / self.pixels_per_second
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw timeline header with time markers
        self.draw_timeline_header(painter)
        
        # Draw player rows and abilities
        self.draw_players(painter)
        
        # Draw markers on top
        self.draw_markers(painter)
    
    def draw_timeline_header(self, painter):
        # Background
        painter.fillRect(0, 0, self.width(), self.header_height, QColor(240, 240, 240))
        
        # Draw time markers
        for sec in range(0, self.duration + 1):
            x = self.time_to_x(sec)
            
            # Major marker every 60 seconds (1 minute)
            if sec % 60 == 0:
                painter.setPen(QPen(QColor(100, 100, 100), 2))
                painter.drawLine(x, 0, x, self.header_height)
                
                # Time label
                minutes = sec // 60
                painter.setFont(QFont("Arial", 10, QFont.Bold))
                painter.drawText(x +2, 15, f"{minutes}m")
            
            # Minor marker every 5 seconds with labels
            elif sec % 5 == 0:
                painter.setPen(QPen(QColor(180, 180, 180), 1))
                painter.drawLine(x, self.header_height - 30, x, self.header_height)
                
                # Show seconds within the minute (resets at each minute)
                seconds_in_minute = sec % 60
                painter.setFont(QFont("Arial", 8))
                painter.setPen(QPen(QColor(120, 120, 120)))
                painter.drawText(x +2, self.header_height - 22, f"{seconds_in_minute}")
        
        # Draw vertical grid lines extending down
        painter.setPen(QPen(QColor(220, 220, 220), 1))
        for sec in range(0, self.duration + 1, 5):
            x = self.time_to_x(sec)
            painter.drawLine(x, self.header_height, x, self.height())
    
    def draw_players(self, painter):
        y = self.header_height
        
        for player_idx, player in enumerate(self.players):
            # Player name background
            painter.fillRect(0, y, self.left_margin, self.row_height, 
                           QColor(200, 200, 220) if player_idx % 2 == 0 else QColor(180, 180, 200))
            
            # Player name
            painter.setPen(QPen(QColor(0, 0, 0)))
            painter.setFont(QFont("Arial", 10, QFont.Bold))
            painter.drawText(10, y + 25, player.name)
            
            # Player row background
            color = QColor(245, 245, 250) if player_idx % 2 == 0 else QColor(235, 235, 245)
            color.setAlpha(150)  # 150 out of 255 for semi-transparency
            painter.fillRect(self.left_margin, y, self.width() - self.left_margin, self.row_height, color)
            
            y += self.row_height

            
            # Draw abilities for this player
            for ability_idx, ability in enumerate(player.abilities):
                # Ability name background
                bg_color = QColor(220, 230, 240) if player_idx % 2 == 0 else QColor(210, 220, 235)
                painter.fillRect(0, y, self.left_margin, 30, bg_color)
                
                # Ability name
                painter.setPen(QPen(QColor(0, 0, 0)))
                painter.setFont(QFont("Arial", 9))
                painter.drawText(20, y + 18, ability.name)
                
                # Ability row background
                color = QColor(250, 250, 255) if player_idx % 2 == 0 else QColor(245, 245, 250)
                color.setAlpha(150)  # 150 out of 255 for semi-transparency
                painter.fillRect(self.left_margin, y, self.width() - self.left_margin, 30, color)
                
                # Draw ability uses
                for use_idx, (start_time, end_time) in enumerate(ability.uses):
                    start_x = self.time_to_x(start_time)
                    end_x = self.time_to_x(end_time)
                    width = end_x - start_x
                    
                    # Ability duration bar (solid)
                    painter.fillRect(int(start_x), y, int(width), 30, QColor(ability.color))
                   
                    
                    # Cooldown extension (transparent)
                    if ability.cooldown > 0:
                        cooldown_end_time = start_time + ability.cooldown
                        if cooldown_end_time <= self.duration:
                            cooldown_start_x = end_x
                            cooldown_end_x = self.time_to_x(cooldown_end_time)
                            cooldown_width = cooldown_end_x - cooldown_start_x
                            
                            # Draw transparent cooldown bar
                            transparent_color = QColor(ability.color)
                            transparent_color.setAlpha(60)  # Low alpha for transparency
                            painter.fillRect(int(cooldown_start_x), y , int(cooldown_width), 30, transparent_color)

                     # Border for active duration (highlight if selected)
                    if (self.selected_ability == ability and 
                        self.selected_ability_use_index == use_idx and
                        self.selected_player_idx == player_idx):
                        painter.setPen(QPen(QColor(255, 255, 0), 3))  # Yellow highlight
                    else:
                        painter.setPen(QPen(QColor(0, 0, 0), 1))

                    painter.drawRect(int(start_x), y , int(width+cooldown_width), 30)
                
                y += 30
    
    def draw_markers(self, painter):
        """Draw marker pins on the timeline"""
        for marker in self.markers:
            x = self.time_to_x(marker.time)
            
            # Draw vertical line
            painter.setPen(QPen(QColor(marker.color), 3, Qt.DashLine))
            painter.drawLine(int(x), self.header_height, int(x), self.height())
            
            # Draw pin/flag at the top
            painter.setPen(QPen(QColor(marker.color), 2))
            painter.setBrush(QBrush(QColor(marker.color)))
            
            # Create a flag shape
            flag_path = QPainterPath()
            flag_path.moveTo(x, 25)
            flag_path.lineTo(x + 40, 35)
            flag_path.lineTo(x, 45)
            flag_path.closeSubpath()
            painter.drawPath(flag_path)
            
            # Draw marker name
            painter.setPen(QPen(QColor(255, 255, 255)))
            painter.setFont(QFont("Arial", 8, QFont.Bold))
            painter.drawText(int(x + 5), 40, marker.name[:6])  # Limit to 6 chars
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            x = event.position().x()
            y = event.position().y()
            
            # Ctrl+Click on header to add marker
            if y < self.header_height and event.modifiers() & Qt.ControlModifier:
                time = self.x_to_time(x)
                if 0 <= time <= self.duration and hasattr(self, 'marker_add_requested'):
                    self.marker_add_requested(time)
                return
            
            if y < self.header_height:
                return
            
            # Find which player and ability row was clicked
            current_y = self.header_height
            for player_idx, player in enumerate(self.players):
                current_y += self.row_height
                
                for ability_idx, ability in enumerate(player.abilities):
                    if current_y <= y < current_y + 30:
                        time = self.x_to_time(x)
                        
                        # Check if clicking on existing ability use
                        clicked_on_ability = False
                        for use_idx, (start_time, end_time) in enumerate(ability.uses):
                            if start_time <= time <= end_time:
                                # Select and start dragging this ability use
                                self.selected_ability = ability
                                self.selected_ability_use_index = use_idx
                                self.selected_player_idx = player_idx
                                self.dragging_ability = True
                                self.drag_start_time = time
                                clicked_on_ability = True
                                self.update()
                                return
                        
                        # If didn't click on existing ability, deselect and add new
                        if not clicked_on_ability:
                            self.selected_ability = None
                            self.selected_ability_use_index = None
                            self.selected_player_idx = None
                            if 0 <= time <= self.duration:
                                ability.add_use(time)
                                self.update()
                        return
                    current_y += 30
            
            # Clicked on empty space, deselect
            self.selected_ability = None
            self.selected_ability_use_index = None
            self.selected_player_idx = None
            self.update()
        
        elif event.button() == Qt.RightButton:
            x = event.position().x()
            y = event.position().y()
            
            # Right-click on header to remove marker
            if y < self.header_height:
                time = self.x_to_time(x)
                self.remove_marker(time)
                return
        
        elif event.button() == Qt.MiddleButton:
            # Start dragging
            self.dragging = True
            self.last_drag_pos = event.position().toPoint()
            self.setCursor(Qt.ClosedHandCursor)
    
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MiddleButton:
            self.dragging = False
            self.last_drag_pos = None
            self.setCursor(Qt.ArrowCursor)
        elif event.button() == Qt.LeftButton:
            if self.dragging_ability:
                self.dragging_ability = False
                self.drag_start_time = None
                # Keep the ability selected after dragging
    
    def mouseMoveEvent(self, event):
        if self.dragging and self.last_drag_pos:
            # Calculate delta
            delta = event.position().toPoint() - self.last_drag_pos
            self.last_drag_pos = event.position().toPoint()
            
            # Get the scroll area parent
            scroll_area = self.parent()
            if scroll_area and hasattr(scroll_area, 'horizontalScrollBar'):
                h_scroll = scroll_area.horizontalScrollBar()
                v_scroll = scroll_area.verticalScrollBar()
                
                # Move scrollbars (inverted for natural dragging feel)
                h_scroll.setValue(h_scroll.value() - delta.x())
                v_scroll.setValue(v_scroll.value() - delta.y())
        
        elif self.dragging_ability and self.selected_ability and self.selected_ability_use_index is not None:
            # Drag ability along x-axis
            x = event.position().x()
            new_time = self.x_to_time(x)
            
            if 0 <= new_time <= self.duration:
                use = self.selected_ability.uses[self.selected_ability_use_index]
                old_start_time = use[0]
                time_diff = new_time - self.drag_start_time
                
                # Update the ability use position
                new_start_time = old_start_time + time_diff
                new_end_time = new_start_time + self.selected_ability.duration
                
                if 0 <= new_start_time and new_end_time <= self.duration:
                    self.selected_ability.uses[self.selected_ability_use_index] = (new_start_time, new_end_time)
                    self.drag_start_time = new_time
                    self.update()
    def keyPressEvent(self, event):
        """Handle keyboard events"""
        if event.key() == Qt.Key_Delete:
            # Delete selected ability use
            if self.selected_ability and self.selected_ability_use_index is not None:
                self.selected_ability.uses.pop(self.selected_ability_use_index)
                self.selected_ability = None
                self.selected_ability_use_index = None
                self.selected_player_idx = None
                self.update()     

    def keyPressEvent(self, event):
        """Handle keyboard events"""
        if event.key() == Qt.Key_Delete:
            # Delete selected ability use
            if self.selected_ability and self.selected_ability_use_index is not None:
                self.selected_ability.uses.pop(self.selected_ability_use_index)
                self.selected_ability = None
                self.selected_ability_use_index = None
                self.selected_player_idx = None
                self.update()

    def wheelEvent(self, event):
        """Handle mouse wheel for zooming"""
        # Get mouse position relative to timeline
        mouse_x = event.position().x()
        
        # Calculate time at mouse position before zoom
        time_at_mouse = self.x_to_time(mouse_x)
        
        # Get scroll delta (positive = zoom in, negative = zoom out)
        delta = event.angleDelta().y()
        
        # Calculate new zoom level
        zoom_factor = 1.1 if delta > 0 else 0.9
        new_pixels_per_second = self.pixels_per_second * zoom_factor
        
        # Clamp zoom level
        new_pixels_per_second = max(self.min_pixels_per_second, 
                                    min(self.max_pixels_per_second, new_pixels_per_second))
        
        # Only update if zoom level actually changed
        if abs(new_pixels_per_second - self.pixels_per_second) > 0.01:
            self.pixels_per_second = new_pixels_per_second
            
            # Update widget size
            self.update_size()
            
            # Calculate new x position for the same time
            new_x = self.time_to_x(time_at_mouse)
            
            # Adjust scroll position to keep mouse over the same time
            scroll_area = self.parent()
            if scroll_area and hasattr(scroll_area, 'horizontalScrollBar'):
                h_scroll = scroll_area.horizontalScrollBar()
                # Calculate how much to adjust scroll to keep time under mouse
                scroll_adjustment = new_x - mouse_x
                h_scroll.setValue(h_scroll.value() + int(scroll_adjustment))
            
            self.update()
        
        event.accept()