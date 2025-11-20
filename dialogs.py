# dialogs.py
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                               QLineEdit, QSpinBox, QPushButton, QColorDialog)
from PySide6.QtGui import QColor, QPixmap

class AddPlayerDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Player")
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Player Name:"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)
        
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def get_name(self):
        return self.name_input.text()

class AddAbilityDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Ability")
        self.setModal(True)
        self.selected_color = QColor(100, 150, 255)
        
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Ability Name:"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)
        
        layout.addWidget(QLabel("Duration (seconds):"))
        self.duration_input = QSpinBox()
        self.duration_input.setRange(1, 300)
        self.duration_input.setValue(10)
        layout.addWidget(self.duration_input)
        
        layout.addWidget(QLabel("Cooldown (seconds):"))
        self.cooldown_input = QSpinBox()
        self.cooldown_input.setRange(0, 600)
        self.cooldown_input.setValue(60)
        layout.addWidget(self.cooldown_input)
        
        color_btn = QPushButton("Choose Color")
        color_btn.clicked.connect(self.choose_color)
        layout.addWidget(color_btn)
        
        self.color_preview = QLabel()
        self.color_preview.setFixedSize(100, 30)
        self.update_color_preview()
        layout.addWidget(self.color_preview)
        
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def choose_color(self):
        color = QColorDialog.getColor(self.selected_color, self)
        if color.isValid():
            self.selected_color = color
            self.update_color_preview()
    
    def update_color_preview(self):
        pixmap = QPixmap(100, 30)
        pixmap.fill(self.selected_color)
        self.color_preview.setPixmap(pixmap)
    
    def get_ability(self):
        return (
            self.name_input.text(),
            self.duration_input.value(),
            self.cooldown_input.value(),
            self.selected_color.name()
        )

class AddMarkerDialog(QDialog):
    def __init__(self, default_time=0, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Marker")
        self.setModal(True)
        self.selected_color = QColor(255, 85, 85)
        
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Marker Name:"))
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("e.g., Phase 2, Boss Enrage")
        layout.addWidget(self.name_input)
        
        layout.addWidget(QLabel("Time (seconds):"))
        self.time_input = QSpinBox()
        self.time_input.setRange(0, 1200)
        self.time_input.setValue(int(default_time))
        layout.addWidget(self.time_input)
        
        color_btn = QPushButton("Choose Color")
        color_btn.clicked.connect(self.choose_color)
        layout.addWidget(color_btn)
        
        self.color_preview = QLabel()
        self.color_preview.setFixedSize(100, 30)
        self.update_color_preview()
        layout.addWidget(self.color_preview)
        
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def choose_color(self):
        color = QColorDialog.getColor(self.selected_color, self)
        if color.isValid():
            self.selected_color = color
            self.update_color_preview()
    
    def update_color_preview(self):
        pixmap = QPixmap(100, 30)
        pixmap.fill(self.selected_color)
        self.color_preview.setPixmap(pixmap)
    
    def get_marker(self):
        return (
            self.name_input.text(),
            self.time_input.value(),
            self.selected_color.name()
        )