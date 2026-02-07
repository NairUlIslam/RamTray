
import sys
import os
import psutil
from PyQt6.QtWidgets import (QApplication, QSystemTrayIcon, QMenu, QWidget, 
                             QVBoxLayout, QLabel)
from PyQt6.QtGui import (QIcon, QPainter, QColor, QFont, QAction, QPixmap)
from PyQt6.QtCore import (Qt, QTimer, QSize, QPoint)

# --- THEME CONFIG ---
C_BG = "#09090b"          # Deep Dark
C_ACCENT_LOW = "#818cf8"  # Indigo
C_ACCENT_MED = "#fbbf24"  # Amber
C_ACCENT_HIGH = "#f87171" # Red
C_TEXT = "#fafafa"        # Clean White
C_TEXT_USAGE = "#e4e4e7"  # Bright Zinc (High contrast for GB info)

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | 
                            Qt.WindowType.WindowStaysOnTopHint | 
                            Qt.WindowType.Tool |
                            Qt.WindowType.X11BypassWindowManagerHint)
        
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowOpacity(0.92) # Solid feel, slight edge
        
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(10, 5, 10, 5)
        self.layout.setSpacing(0)
        self.setLayout(self.layout)
        
        self.pct_label = QLabel("--%")
        self.pct_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pct_label.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {C_TEXT}; border: none; background: transparent;")
        
        self.use_label = QLabel("-- / -- GB")
        self.use_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.use_label.setStyleSheet(f"font-size: 10px; font-weight: 600; color: {C_TEXT_USAGE}; border: none; background: transparent;")
        
        self.layout.addWidget(self.pct_label)
        self.layout.addWidget(self.use_label)
        
        self.setFixedSize(110, 60)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QColor(C_BG))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(self.rect(), 12, 12)

    def update_stats(self):
        try:
            mem = psutil.virtual_memory()
            pct = int(mem.percent)
            used = mem.used / (1024**3)
            total = mem.total / (1024**3)
            
            self.pct_label.setText(f"{pct}%")
            self.use_label.setText(f"{used:.1f} / {total:.0f} GB")
            
            color = C_ACCENT_LOW
            if pct >= 60: color = C_ACCENT_MED
            if pct >= 85: color = C_ACCENT_HIGH
            self.pct_label.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {color}; border: none; background: transparent;")
        except:
            pass

class RamApp(QApplication):
    def __init__(self, sys_argv):
        super().__init__(sys_argv)
        self.setQuitOnLastWindowClosed(False)
        
        self.overlay = Overlay()
        self.tray = QSystemTrayIcon(self)
        self.update_icon(0)
        
        self.menu = QMenu()
        self.menu.setStyleSheet(f"background-color: #18181b; color: {C_TEXT}; border: 1px solid #27272a;")
        
        self.toggle_action = QAction("Show Overlay", self)
        self.toggle_action.triggered.connect(self.toggle_overlay)
        self.menu.addAction(self.toggle_action)
        
        self.menu.addSeparator()
        
        self.quit_action = QAction("Quit", self)
        self.quit_action.triggered.connect(self.quit)
        self.menu.addAction(self.quit_action)
        
        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)
        self.timer.start(2000)
        
    def refresh(self):
        mem = psutil.virtual_memory()
        self.update_icon(mem.percent)
        if self.overlay.isVisible():
            self.overlay.update_stats()
            
    def update_icon(self, percent):
        size = 64
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Tray Icon BG (Slightly lighter than pure black for definition)
        painter.setBrush(QColor("#1e1e2e"))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(2, 2, 60, 60)
        
        color = C_ACCENT_LOW
        if percent >= 60: color = C_ACCENT_MED
        if percent >= 85: color = C_ACCENT_HIGH
        
        # Background Ring
        pen = painter.pen()
        pen.setWidth(9)
        pen.setColor(QColor("#45475a")) 
        painter.setPen(pen)
        painter.drawArc(10, 10, 44, 44, 0, 360 * 16)
        
        # Progress Arc
        pen.setColor(QColor(color))
        painter.setPen(pen)
        span = int(percent * 3.6 * 16)
        painter.drawArc(10, 10, 44, 44, 90 * 16, -span)
        
        # Center Text - Maximum readability
        painter.setPen(QColor("#ffffff"))
        font = QFont("Sans", 28, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, str(int(percent)))
        
        painter.end()
        self.tray.setIcon(QIcon(pixmap))
        self.tray.setToolTip(f"RamTray: {int(percent)}%")

    def on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.toggle_overlay()

    def toggle_overlay(self):
        if self.overlay.isVisible():
            self.overlay.hide()
            self.toggle_action.setText("Show Overlay")
        else:
            screen = self.primaryScreen().geometry()
            x = screen.width() - self.overlay.width() - 20
            # Just above the default tray position
            y = screen.height() - self.overlay.height() - 50
            self.overlay.move(x, y)
            self.overlay.update_stats()
            self.overlay.show()
            self.toggle_action.setText("Hide Overlay")

if __name__ == "__main__":
    app = RamApp(sys.argv)
    sys.exit(app.exec())
