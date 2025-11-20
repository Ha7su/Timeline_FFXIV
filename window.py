# window.py
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                               QPushButton, QLabel, QScrollArea, QComboBox)
from PySide6.QtCore import Qt
from timeline import TimelineCanvas
from players import Player
from abilities import Ability
from markers import Marker
from dialogs import AddPlayerDialog, AddAbilityDialog, AddMarkerDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fight Timeline Manager")
        self.setGeometry(100, 100, 1400, 800)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        
        # Control panel
        control_layout = QHBoxLayout()
        
        add_player_btn = QPushButton("Add Player")
        add_player_btn.clicked.connect(self.add_player)
        control_layout.addWidget(add_player_btn)
        
        self.player_combo = QComboBox()
        control_layout.addWidget(QLabel("Select Player:"))
        control_layout.addWidget(self.player_combo)
        
        add_ability_btn = QPushButton("Add Ability")
        add_ability_btn.clicked.connect(self.add_ability)
        control_layout.addWidget(add_ability_btn)
        
        control_layout.addWidget(QLabel("|"))
        
        add_marker_btn = QPushButton("Add Marker")
        add_marker_btn.clicked.connect(self.add_marker)
        control_layout.addWidget(add_marker_btn)
        
        control_layout.addStretch()
        
        clear_btn = QPushButton("Clear All")
        clear_btn.clicked.connect(self.clear_all)
        control_layout.addWidget(clear_btn)
        
        main_layout.addLayout(control_layout)
        
        # Instructions
        instructions = QLabel("Left Click: Add ability use | Right Click: Remove ability/marker | Middle Click + Drag: Pan | Mouse Wheel: Zoom | Ctrl+Click header: Add marker")
        instructions.setStyleSheet("padding: 5px; background-color: #f0f0f0;")
        main_layout.addWidget(instructions)
        
        # Timeline scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(False)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        
        self.timeline = TimelineCanvas(duration=1200)  # 20 minutes
        self.timeline.marker_add_requested = self.add_marker_at_time
        scroll_area.setWidget(self.timeline)
        
        main_layout.addWidget(scroll_area)
    
    def add_player(self):
        dialog = AddPlayerDialog(self)
        if dialog.exec():
            name = dialog.get_name()
            if name:
                player = Player(name)
                self.timeline.add_player(player)
                self.player_combo.addItem(name)
    
    def add_ability(self):
        if self.player_combo.count() == 0:
            return
        
        dialog = AddAbilityDialog(self)
        if dialog.exec():
            name, duration, cooldown, color = dialog.get_ability()
            if name:
                player_idx = self.player_combo.currentIndex()
                ability = Ability(name, 0, duration, cooldown, color)
                self.timeline.players[player_idx].add_ability(ability)
                self.timeline.update_size()
                self.timeline.update()
    
    def add_marker(self):
        dialog = AddMarkerDialog(parent=self)
        if dialog.exec():
            name, time, color = dialog.get_marker()
            if name:
                marker = Marker(name, time, color)
                self.timeline.add_marker(marker)
    
    def add_marker_at_time(self, time):
        """Add marker at specific time (called from Ctrl+Click on timeline)"""
        dialog = AddMarkerDialog(default_time=time, parent=self)
        if dialog.exec():
            name, time, color = dialog.get_marker()
            if name:
                marker = Marker(name, time, color)
                self.timeline.add_marker(marker)
    
    def clear_all(self):
        self.timeline.players.clear()
        self.timeline.markers.clear()
        self.player_combo.clear()
        self.timeline.update_size()
        self.timeline.update()