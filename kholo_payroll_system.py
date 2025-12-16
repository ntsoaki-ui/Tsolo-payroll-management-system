import sys
import csv
import os
from datetime import datetime
import json
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

# ==================== DATA MODELS ====================
class Employee:
    def __init__(self, emp_id, name, dept, position, basic_salary, hours):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.position = position
        self.basic_salary = float(basic_salary)
        self.hours = float(hours)

class Database:
    def __init__(self):
        self.employees_file = "employees.json"
        self.users_file = "users.json"
        
    def load_employees(self):
        if not os.path.exists(self.employees_file):
            return self.create_sample_data()
        with open(self.employees_file, 'r') as f:
            data = json.load(f)
            return [Employee(**emp) for emp in data]
    
    def save_employees(self, employees):
        with open(self.employees_file, 'w') as f:
            data = [{'emp_id': e.emp_id, 'name': e.name, 'dept': e.dept, 
                     'position': e.position, 'basic_salary': e.basic_salary, 
                     'hours': e.hours} for e in employees]
            json.dump(data, f, indent=2)
    
    def create_sample_data(self):
        employees = [
            Employee("E001", "Mpho Thamae", "IT", "Senior Developer", 45000, 40),
            Employee("E002", "Lerato Phakisi", "HR", "HR Manager", 38000, 40),
            Employee("E003", "Thabo Rantsho", "Finance", "Accountant", 35000, 40),
            Employee("E004", "Puseletso Nkoe", "Marketing", "Marketing Officer", 32000, 42),
            Employee("E005", "Kagiso Molefe", "Sales", "Sales Executive", 30000, 45),
            Employee("E006", "Naledi Mokoena", "Operations", "Operations Manager", 42000, 38)
        ]
        self.save_employees(employees)
        return employees

# ==================== FIXED STYLESHEET ====================
STYLESHEET = """
/* Main Window */
QMainWindow {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                               stop:0 #1a2980, stop:1 #26d0ce);
}

/* Login Container */
QWidget#loginContainer {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 20px;
    border: 3px solid #4a00e0;
}

/* Labels */
QLabel#mainTitle {
    font-size: 32px;
    font-weight: bold;
    color: #4a00e0;
    padding: 10px;
}

QLabel#subTitle {
    font-size: 16px;
    color: #666;
    padding: 5px;
}

/* Buttons */
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                               stop:0 #4a00e0, stop:1 #8e2de2);
    color: white;
    border: none;
    border-radius: 15px;
    padding: 15px 30px;
    font-weight: bold;
    font-size: 14px;
    margin: 5px;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                               stop:0 #8e2de2, stop:1 #4a00e0);
    border: 2px solid white;
}

QPushButton:pressed {
    background: #4a00e0;
}

QPushButton#sidebarButton {
    background: transparent;
    color: white;
    border: none;
    text-align: left;
    padding: 15px 20px;
    font-weight: bold;
    border-left: 4px solid transparent;
    min-height: 50px;
}

QPushButton#sidebarButton:hover {
    background: rgba(255, 255, 255, 0.1);
    border-left: 4px solid #4a00e0;
}

QPushButton#sidebarButton:checked {
    background: rgba(255, 255, 255, 0.2);
    border-left: 4px solid #4a00e0;
}

/* Sidebar */
QWidget#sidebar {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                               stop:0 #141e30, stop:1 #243b55);
    min-width: 250px;
    max-width: 300px;
}

/* Table Widget */
QTableWidget {
    background-color: white;
    border: 2px solid #4a00e0;
    border-radius: 10px;
    alternate-background-color: #f8f9fa;
    selection-background-color: #4a00e0;
    selection-color: white;
    gridline-color: #e0e0e0;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #e0e0e0;
}

QHeaderView::section {
    background-color: #4a00e0;
    color: white;
    padding: 10px;
    border: none;
    font-weight: bold;
    font-size: 11px;
}

/* Cards */
QFrame#card {
    background-color: white;
    border-radius: 15px;
    border: 2px solid #4a00e0;
    padding: 15px;
    min-width: 200px;
}

QLabel#cardTitle {
    font-size: 16px;
    font-weight: bold;
    color: #4a00e0;
    padding: 5px;
}

QLabel#cardValue {
    font-size: 28px;
    font-weight: bold;
    color: #8e2de2;
    padding: 5px;
}

/* Input Fields */
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
    background-color: white;
    border: 2px solid #8e2de2;
    border-radius: 8px;
    padding: 10px;
    font-size: 14px;
    selection-background-color: #4a00e0;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border: 2px solid #4a00e0;
    background-color: #f8f9fa;
}

/* Group Box */
QGroupBox {
    border: 2px solid #4a00e0;
    border-radius: 12px;
    margin-top: 15px;
    padding-top: 15px;
    font-weight: bold;
    color: #4a00e0;
    font-size: 13px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 15px;
    padding: 0 10px;
    background-color: white;
}

/* Scroll Area */
QScrollArea {
    border: none;
    background: transparent;
}

/* Text Edit */
QTextEdit {
    background-color: white;
    border: 2px solid #4a00e0;
    border-radius: 10px;
    padding: 12px;
    font-size: 13px;
    color: #333;
}

/* List Widget */
QListWidget {
    background-color: white;
    border: 2px solid #4a00e0;
    border-radius: 10px;
    outline: none;
}

QListWidget::item {
    padding: 10px;
    border-bottom: 1px solid #e0e0e0;
}

QListWidget::item:selected {
    background-color: #4a00e0;
    color: white;
    border-radius: 5px;
}

/* Dialog */
QDialog {
    background-color: white;
    border: 2px solid #4a00e0;
    border-radius: 15px;
}

/* Message Box */
QMessageBox {
    background-color: white;
    border: 2px solid #4a00e0;
    border-radius: 15px;
}

QMessageBox QLabel {
    color: #333;
    font-size: 13px;
}

/* Tab Widget */
QTabWidget::pane {
    border: 2px solid #4a00e0;
    border-radius: 10px;
    background-color: white;
}

QTabBar::tab {
    background-color: #f0f0f0;
    color: #666;
    padding: 10px 20px;
    margin-right: 2px;
    border-radius: 5px;
    font-weight: bold;
    font-size: 12px;
}

QTabBar::tab:selected {
    background-color: #4a00e0;
    color: white;
}

QTabBar::tab:hover:!selected {
    background-color: #e0e0e0;
}

/* Scrollbar */
QScrollBar:vertical {
    border: none;
    background: #f0f0f0;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background: #c0c0c0;
    border-radius: 5px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background: #a0a0a0;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
    height: 0;
}

/* Status Bar */
QStatusBar {
    background: rgba(0, 0, 0, 0.1);
    color: white;
    font-size: 11px;
}

/* Tool Button */
QToolButton {
    background: transparent;
    border: none;
    padding: 5px;
}

QToolButton:hover {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 5px;
}
"""

# ==================== RESPONSIVE LOGIN PAGE ====================
class FancyLogin(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔐 KHOLO PAYROLL - Secure Login")
        self.setMinimumSize(400, 500)
        self.setStyleSheet(STYLESHEET)
        self.init_ui()
        
    def init_ui(self):
        # Create scroll area for small screens
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        main_widget = QWidget()
        layout = QVBoxLayout(main_widget)
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Logo and Title
        logo_label = QLabel("💰")
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setStyleSheet("""
            font-size: 60px;
            padding: 15px;
            background: qradialgradient(cx:0.5, cy:0.5, radius:0.5,
                                       fx:0.5, fy:0.5,
                                       stop:0 rgba(74, 0, 224, 0.3),
                                       stop:1 transparent);
            border-radius: 80px;
        """)
        
        title_label = QLabel("KHOLO PAYROLL SYSTEM")
        title_label.setObjectName("mainTitle")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setWordWrap(True)
        
        subtitle_label = QLabel("Enterprise Payroll Management Solution")
        subtitle_label.setObjectName("subTitle")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setWordWrap(True)
        
        # Login Container
        login_container = QWidget()
        login_container.setObjectName("loginContainer")
        login_layout = QVBoxLayout(login_container)
        login_layout.setSpacing(20)
        login_layout.setContentsMargins(25, 25, 25, 25)
        
        # Username Field
        username_label = QLabel("👤 Username")
        username_label.setStyleSheet("font-weight: bold; color: #4a00e0; font-size: 13px;")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(40)
        
        # Password Field
        password_label = QLabel("🔒 Password")
        password_label.setStyleSheet("font-weight: bold; color: #4a00e0; font-size: 13px;")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(40)
        
        # Login Button
        self.login_btn = QPushButton("🚀 LOGIN TO SYSTEM")
        self.login_btn.setMinimumHeight(45)
        self.login_btn.clicked.connect(self.authenticate)
        
        # Add to login container
        login_layout.addWidget(username_label)
        login_layout.addWidget(self.username_input)
        login_layout.addWidget(password_label)
        login_layout.addWidget(self.password_input)
        login_layout.addSpacing(15)
        login_layout.addWidget(self.login_btn)
        
        # Footer
        footer_label = QLabel("© 2024 KHOLO PAYROLL SOLUTIONS (PTY) LTD")
        footer_label.setStyleSheet("color: #666; font-size: 11px; padding-top: 15px;")
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer_label.setWordWrap(True)
        
        # Add to main layout
        layout.addWidget(logo_label)
        layout.addWidget(title_label)
        layout.addWidget(subtitle_label)
        layout.addWidget(login_container)
        layout.addWidget(footer_label)
        
        scroll_area.setWidget(main_widget)
        
        # Set main layout
        main_layout = QVBoxLayout(self)
        main_layout.addWidget(scroll_area)
        
    def authenticate(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        users = {
            "admin": {"password": "admin123", "role": "admin"},
            "employee": {"password": "emp123", "role": "employee"}
        }
        
        if username in users and users[username]["password"] == password:
            self.user_role = users[username]["role"]
            self.accept()
        else:
            # Shake animation effect
            self.shake_widget(self.login_btn)
            QMessageBox.warning(self, "Access Denied", 
                              "❌ Invalid credentials!\n\n"
                              "Try:\n• Admin: admin/admin123\n• Employee: employee/emp123")
    
    def shake_widget(self, widget):
        animation = QPropertyAnimation(widget, b"geometry")
        animation.setDuration(300)
        original_geo = widget.geometry()
        
        animation.setKeyValueAt(0, original_geo)
        animation.setKeyValueAt(0.2, original_geo.translated(10, 0))
        animation.setKeyValueAt(0.4, original_geo.translated(-10, 0))
        animation.setKeyValueAt(0.6, original_geo.translated(10, 0))
        animation.setKeyValueAt(0.8, original_geo.translated(-10, 0))
        animation.setKeyValueAt(1, original_geo)
        
        animation.start()

# ==================== RESPONSIVE MAIN APPLICATION ====================
class FancyPayrollSystem(QMainWindow):
    def __init__(self, user_role):
        super().__init__()
        self.user_role = user_role
        self.db = Database()
        self.employees = self.db.load_employees()
        self.salary_records = []
        self.current_employee = None
        
        self.setWindowTitle("KHOLO PAYROLL SOLUTIONS")
        self.setGeometry(100, 50, 1200, 700)  # Smaller default size
        self.setStyleSheet(STYLESHEET)
        
        # Set minimum size
        self.setMinimumSize(800, 600)
        
        # Create status bar
        self.statusBar().showMessage(f"Logged in as {user_role} | {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        
        self.init_ui()
        
        # Handle window resize
        self.resize_timer = QTimer()
        self.resize_timer.setSingleShot(True)
        self.resize_timer.timeout.connect(self.on_window_resized)
    
    def init_ui(self):
        # Central widget with scroll area for responsive design
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        central_widget = QWidget()
        self.setCentralWidget(scroll_area)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # ========== COLLAPSIBLE SIDEBAR ==========
        self.sidebar_container = QWidget()
        self.sidebar_container.setObjectName("sidebar")
        self.sidebar_layout = QVBoxLayout(self.sidebar_container)
        self.sidebar_layout.setContentsMargins(0, 0, 0, 0)
        
        # User Profile Section
        profile_frame = QFrame()
        profile_frame.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                       stop:0 #4a00e0, stop:1 #8e2de2);
            border-bottom: 1px solid white;
        """)
        profile_layout = QVBoxLayout(profile_frame)
        profile_layout.setSpacing(10)
        profile_layout.setContentsMargins(15, 20, 15, 20)
        
        self.avatar_label = QLabel("👑" if self.user_role == "admin" else "👤")
        self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.avatar_label.setStyleSheet("""
            font-size: 36px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 40px;
            padding: 10px;
            border: 2px solid white;
        """)
        
        self.welcome_label = QLabel(f"Welcome, {self.user_role.upper()}")
        self.welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.welcome_label.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
        """)
        self.welcome_label.setWordWrap(True)
        
        self.name_label = QLabel(f"{self.user_role.title()} User")
        self.name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.name_label.setStyleSheet("""
            color: white;
            font-size: 12px;
            padding: 3px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 8px;
        """)
        self.name_label.setWordWrap(True)
        
        profile_layout.addWidget(self.avatar_label)
        profile_layout.addWidget(self.welcome_label)
        profile_layout.addWidget(self.name_label)
        
        # Collapse/Expand button
        self.toggle_sidebar_btn = QToolButton()
        self.toggle_sidebar_btn.setText("◀" if self.sidebar_container.width() > 100 else "▶")
        self.toggle_sidebar_btn.setStyleSheet("""
            QToolButton {
                color: white;
                font-size: 12px;
                font-weight: bold;
            }
        """)
        self.toggle_sidebar_btn.clicked.connect(self.toggle_sidebar)
        profile_layout.addWidget(self.toggle_sidebar_btn)
        
        # Navigation Buttons
        self.nav_widget = QWidget()
        self.nav_layout = QVBoxLayout(self.nav_widget)
        self.nav_layout.setSpacing(3)
        self.nav_layout.setContentsMargins(10, 15, 10, 15)
        
        self.nav_buttons = []
        nav_items = []
        
        if self.user_role == "admin":
            nav_items = [
                ("📊", "Dashboard", "dashboard"),
                ("👥", "Employees", "employees"),
                ("💰", "Payroll", "payroll"),
                ("📈", "Reports", "reports"),
                ("📋", "Payslips", "payslips"),
                ("⚙️", "Settings", "settings")
            ]
        else:
            nav_items = [
                ("📊", "Dashboard", "dashboard"),
                ("💰", "My Salary", "salary"),
                ("📋", "Payslip", "payslip"),
                ("📊", "History", "history")
            ]
        
        for icon, text, tab_id in nav_items:
            btn = QPushButton(f"  {icon} {text}")
            btn.setObjectName("sidebarButton")
            btn.setCheckable(True)
            btn.setProperty("tab_id", tab_id)
            btn.clicked.connect(self.switch_tab)
            self.nav_layout.addWidget(btn)
            self.nav_buttons.append(btn)
        
        self.nav_layout.addStretch()
        
        # Logout Button
        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.2);
                color: white;
                border: 1px solid white;
                border-radius: 8px;
                padding: 10px;
                font-weight: bold;
                margin: 10px;
                font-size: 12px;
            }
            QPushButton:hover {
                background: rgba(255, 255, 255, 0.3);
            }
        """)
        logout_btn.clicked.connect(self.logout)
        
        # Add to sidebar
        self.sidebar_layout.addWidget(profile_frame)
        self.sidebar_layout.addWidget(self.nav_widget)
        self.sidebar_layout.addWidget(logout_btn)
        
        # ========== RESPONSIVE MAIN CONTENT ==========
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet("""
            QStackedWidget {
                background: rgba(255, 255, 255, 0.95);
                border-radius: 15px;
                margin: 10px;
                border: 2px solid #4a00e0;
            }
        """)
        
        # Create tabs
        self.create_tabs()
        
        # Add to main layout
        main_layout.addWidget(self.sidebar_container)
        main_layout.addWidget(self.content_stack, 1)
        
        scroll_area.setWidget(central_widget)
        
        # Set first button as active
        if self.nav_buttons:
            self.nav_buttons[0].setChecked(True)
            self.switch_tab()
            
        # Connect resize event
        self.resizeEvent = self.on_resize
    
    def toggle_sidebar(self):
        if self.sidebar_container.width() > 100:
            # Collapse sidebar
            self.sidebar_container.setFixedWidth(60)
            self.toggle_sidebar_btn.setText("▶")
            self.welcome_label.setVisible(False)
            self.name_label.setVisible(False)
            for btn in self.nav_buttons:
                text = btn.text()
                # Keep only icon
                if "  " in text:
                    btn.setText(text.split("  ")[1].split(" ")[0])
        else:
            # Expand sidebar
            self.sidebar_container.setMinimumWidth(200)
            self.sidebar_container.setMaximumWidth(300)
            self.toggle_sidebar_btn.setText("◀")
            self.welcome_label.setVisible(True)
            self.name_label.setVisible(True)
            for btn in self.nav_buttons:
                # Restore full text
                icon = btn.text()
                tab_id = btn.property("tab_id")
                if tab_id == "dashboard":
                    btn.setText(f"  📊 Dashboard")
                elif tab_id == "employees":
                    btn.setText(f"  👥 Employees")
                elif tab_id == "payroll":
                    btn.setText(f"  💰 Payroll")
                elif tab_id == "reports":
                    btn.setText(f"  📈 Reports")
                elif tab_id == "payslips":
                    btn.setText(f"  📋 Payslips")
                elif tab_id == "settings":
                    btn.setText(f"  ⚙️ Settings")
                elif tab_id == "salary":
                    btn.setText(f"  💰 My Salary")
                elif tab_id == "payslip":
                    btn.setText(f"  📋 My Payslip")
                elif tab_id == "history":
                    btn.setText(f"  📊 History")
    
    def on_resize(self, event):
        super().resizeEvent(event)
        self.resize_timer.start(100)  # Debounce resize events
    
    def on_window_resized(self):
        width = self.width()
        
        # Adjust sidebar based on window width
        if width < 1000:
            if self.sidebar_container.width() > 100:
                self.toggle_sidebar()
        else:
            if self.sidebar_container.width() < 100:
                self.toggle_sidebar()
    
    def create_tabs(self):
        # Dashboard Tab
        self.dashboard_tab = self.create_dashboard()
        self.content_stack.addWidget(self.dashboard_tab)
        
        # Employees Tab (Admin only)
        if self.user_role == "admin":
            self.employees_tab = self.create_employees_tab()
            self.content_stack.addWidget(self.employees_tab)
            
            self.payroll_tab = self.create_payroll_tab()
            self.content_stack.addWidget(self.payroll_tab)
            
            self.reports_tab = self.create_reports_tab()
            self.content_stack.addWidget(self.reports_tab)
            
            self.payslips_tab = self.create_payslips_tab()
            self.content_stack.addWidget(self.payslips_tab)
            
            self.settings_tab = self.create_settings_tab()
            self.content_stack.addWidget(self.settings_tab)
        else:
            # Employee tabs
            self.salary_tab = self.create_employee_salary_tab()
            self.content_stack.addWidget(self.salary_tab)
            
            self.emp_payslip_tab = self.create_employee_payslip_tab()
            self.content_stack.addWidget(self.emp_payslip_tab)
            
            self.history_tab = self.create_history_tab()
            self.content_stack.addWidget(self.history_tab)
    
    def create_dashboard(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title_label = QLabel("📊 Dashboard Overview")
        title_label.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #4a00e0;
            padding-bottom: 8px;
            border-bottom: 1px solid #4a00e0;
        """)
        layout.addWidget(title_label)
        
        # Stats Cards - Responsive grid
        self.stats_widget = QWidget()
        self.stats_layout = QGridLayout(self.stats_widget)
        self.stats_layout.setSpacing(15)
        self.stats_layout.setContentsMargins(0, 0, 0, 0)
        
        layout.addWidget(self.stats_widget)
        
        # Recent Activity with scroll
        activity_group = QGroupBox("📈 Recent Activity")
        activity_layout = QVBoxLayout()
        
        self.activity_list = QListWidget()
        self.activity_list.setMaximumHeight(150)
        
        activity_layout.addWidget(self.activity_list)
        activity_group.setLayout(activity_layout)
        layout.addWidget(activity_group)
        
        # Quick Actions - Horizontal scroll if needed
        if self.user_role == "admin":
            quick_group = QGroupBox("⚡ Quick Actions")
            quick_scroll = QScrollArea()
            quick_scroll.setWidgetResizable(True)
            quick_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
            quick_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            
            quick_widget = QWidget()
            quick_layout = QHBoxLayout(quick_widget)
            quick_layout.setSpacing(10)
            
            actions = [
                ("➕ Add Employee", self.add_employee),
                ("💰 Process Payroll", self.process_payroll),
                ("📊 Generate Report", self.generate_report),
                ("📋 View Payslips", lambda: self.switch_to_tab("payslips"))
            ]
            
            for text, callback in actions:
                btn = QPushButton(text)
                btn.setMinimumHeight(40)
                btn.clicked.connect(callback)
                quick_layout.addWidget(btn)
            
            quick_scroll.setWidget(quick_widget)
            quick_group_layout = QVBoxLayout(quick_group)
            quick_group_layout.addWidget(quick_scroll)
            layout.addWidget(quick_group)
        
        layout.addStretch()
        
        # Update stats initially
        self.update_stats_layout()
        
        return tab
    
    def update_stats_layout(self):
        # Clear existing widgets
        while self.stats_layout.count():
            item = self.stats_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Calculate stats
        total_salary = sum(e.basic_salary for e in self.employees)
        pending = len([e for e in self.employees if e.hours > 40])
        processed = len(self.salary_records)
        
        # Create stat cards
        stats = [
            ("👥 Total Employees", str(len(self.employees)), f"{len([e for e in self.employees if e.dept == 'IT'])} in IT", "#4a00e0"),
            ("💰 Monthly Payroll", f"R {total_salary:,.0f}", f"Avg: R {total_salary/len(self.employees):,.0f}", "#8e2de2"),
            ("⏰ Overtime Hours", str(pending), "Employees with overtime", "#00b09b"),
            ("✅ Processed", str(processed), "Salaries calculated", "#f46b45")
        ]
        
        # Responsive grid: 2x2 on small screens, 4x1 on wide screens
        width = self.width()
        columns = 2 if width < 1000 else 4
        
        for i, (title, value, description, color) in enumerate(stats):
            card = self.create_stat_card(title, value, description, color)
            row = i // columns
            col = i % columns
            self.stats_layout.addWidget(card, row, col)
        
        # Update activity list
        self.activity_list.clear()
        activities = [
            f"✅ Payroll processed for {datetime.now().strftime('%B %Y')}",
            f"👤 {len(self.employees)} employees in system",
            f"💰 Total expenditure: R {total_salary:,.2f}",
            f"📊 Last updated: {datetime.now().strftime('%H:%M')}",
            f"🏢 Departments: IT, HR, Finance, Marketing, Sales, Operations"
        ]
        
        for activity in activities:
            self.activity_list.addItem(activity)
    
    def create_stat_card(self, title, value, description, color):
        card = QFrame()
        card.setObjectName("card")
        card.setStyleSheet(f"""
            QFrame#card {{
                border: 1px solid {color};
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                           stop:0 white, stop:0.8 #f8f9fa);
            }}
        """)
        
        layout = QVBoxLayout(card)
        layout.setSpacing(8)
        layout.setContentsMargins(12, 12, 12, 12)
        
        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")
        title_label.setStyleSheet(f"color: {color}; font-size: 14px;")
        title_label.setWordWrap(True)
        
        value_label = QLabel(value)
        value_label.setObjectName("cardValue")
        value_label.setStyleSheet(f"color: {color}; font-size: 22px;")
        
        desc_label = QLabel(description)
        desc_label.setStyleSheet("color: #666; font-size: 11px;")
        desc_label.setWordWrap(True)
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addWidget(desc_label)
        
        return card
    
    def create_employees_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Title and controls
        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        
        title_label = QLabel("👥 Employee Management")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search...")
        self.search_input.setMaximumWidth(200)
        self.search_input.textChanged.connect(self.filter_employees)
        
        add_btn = QPushButton("➕ Add")
        add_btn.clicked.connect(self.add_employee)
        
        refresh_btn = QPushButton("🔄")
        refresh_btn.clicked.connect(self.refresh_employees)
        
        header_layout.addWidget(title_label)
        header_layout.addWidget(self.search_input)
        header_layout.addStretch()
        header_layout.addWidget(refresh_btn)
        header_layout.addWidget(add_btn)
        
        # Employee table with scroll
        table_scroll = QScrollArea()
        table_scroll.setWidgetResizable(True)
        
        self.employee_table = QTableWidget()
        self.employee_table.setColumnCount(7)
        self.employee_table.setHorizontalHeaderLabels(["ID", "Name", "Department", "Position", "Salary", "Hours", "Actions"])
        self.employee_table.horizontalHeader().setStretchLastSection(True)
        self.employee_table.verticalHeader().setDefaultSectionSize(40)
        
        self.load_employee_table()
        
        table_scroll.setWidget(self.employee_table)
        
        layout.addWidget(header_widget)
        layout.addWidget(table_scroll)
        
        return tab
    
    def create_payroll_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("💰 Payroll Processing")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Controls
        controls_widget = QWidget()
        controls_layout = QHBoxLayout(controls_widget)
        controls_layout.setSpacing(10)
        
        month_combo = QComboBox()
        month_combo.addItems(["January", "February", "March", "April", "May", "June",
                            "July", "August", "September", "October", "November", "December"])
        month_combo.setCurrentText(datetime.now().strftime("%B"))
        month_combo.setMaximumWidth(150)
        
        year_spin = QSpinBox()
        year_spin.setRange(2020, 2030)
        year_spin.setValue(datetime.now().year)
        year_spin.setMaximumWidth(100)
        
        process_btn = QPushButton("💰 Process")
        process_btn.clicked.connect(self.process_payroll)
        
        payslip_btn = QPushButton("📄 All Payslips")
        payslip_btn.clicked.connect(self.generate_all_payslips)
        
        controls_layout.addWidget(QLabel("Month:"))
        controls_layout.addWidget(month_combo)
        controls_layout.addWidget(QLabel("Year:"))
        controls_layout.addWidget(year_spin)
        controls_layout.addStretch()
        controls_layout.addWidget(payslip_btn)
        controls_layout.addWidget(process_btn)
        
        # Payroll table with scroll
        table_scroll = QScrollArea()
        table_scroll.setWidgetResizable(True)
        
        self.payroll_table = QTableWidget()
        self.payroll_table.setColumnCount(8)
        self.payroll_table.setHorizontalHeaderLabels(["Employee", "Basic", "Hours", "Overtime", "Gross", "Tax", "Deductions", "Net"])
        self.payroll_table.horizontalHeader().setStretchLastSection(True)
        self.payroll_table.verticalHeader().setDefaultSectionSize(40)
        
        table_scroll.setWidget(self.payroll_table)
        
        layout.addWidget(controls_widget)
        layout.addWidget(table_scroll)
        
        return tab
    
    def create_reports_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("📊 Reports & Analytics")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Report types
        report_group = QGroupBox("📋 Report Types")
        report_layout = QVBoxLayout()
        
        self.report_list = QListWidget()
        self.report_list.addItems([
            "📊 Monthly Payroll Summary",
            "👥 Department-wise Analysis",
            "💰 Salary Distribution Report",
            "📈 Overtime Analysis",
            "🏢 Company-wide Report"
        ])
        
        report_layout.addWidget(self.report_list)
        report_group.setLayout(report_layout)
        layout.addWidget(report_group)
        
        # Generate button
        generate_btn = QPushButton("📥 Generate Selected Report")
        generate_btn.clicked.connect(self.generate_selected_report)
        layout.addWidget(generate_btn)
        
        # Report display with scroll
        report_scroll = QScrollArea()
        report_scroll.setWidgetResizable(True)
        
        self.report_display = QTextEdit()
        self.report_display.setReadOnly(True)
        
        report_scroll.setWidget(self.report_display)
        layout.addWidget(report_scroll)
        
        return tab
    
    def create_payslips_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("📋 Payslip Management")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Payslip list
        payslip_group = QGroupBox("🖨️ Available Payslips")
        payslip_layout = QVBoxLayout()
        
        self.payslip_list = QListWidget()
        for emp in self.employees:
            self.payslip_list.addItem(f"{emp.name} - {datetime.now().strftime('%B %Y')}")
        
        payslip_layout.addWidget(self.payslip_list)
        payslip_group.setLayout(payslip_layout)
        layout.addWidget(payslip_group)
        
        # Actions
        actions_widget = QWidget()
        actions_layout = QHBoxLayout(actions_widget)
        actions_layout.setSpacing(10)
        
        view_btn = QPushButton("👁️ View")
        view_btn.clicked.connect(self.view_payslip)
        
        print_btn = QPushButton("🖨️ Print")
        print_btn.clicked.connect(self.print_payslip)
        
        export_btn = QPushButton("📤 Export")
        export_btn.clicked.connect(self.export_payslip)
        
        actions_layout.addWidget(view_btn)
        actions_layout.addWidget(print_btn)
        actions_layout.addWidget(export_btn)
        actions_layout.addStretch()
        
        layout.addWidget(actions_widget)
        
        return tab
    
    def create_settings_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("⚙️ System Settings")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Settings form with scroll
        settings_scroll = QScrollArea()
        settings_scroll.setWidgetResizable(True)
        
        settings_widget = QWidget()
        settings_layout = QVBoxLayout(settings_widget)
        settings_layout.setSpacing(15)
        
        settings_group = QGroupBox("System Configuration")
        group_layout = QFormLayout()
        group_layout.setSpacing(10)
        
        # Tax rate
        self.tax_rate = QDoubleSpinBox()
        self.tax_rate.setRange(0, 50)
        self.tax_rate.setValue(15)
        self.tax_rate.setSuffix("%")
        
        # Insurance rate
        self.insurance_rate = QDoubleSpinBox()
        self.insurance_rate.setRange(0, 20)
        self.insurance_rate.setValue(5)
        self.insurance_rate.setSuffix("%")
        
        # Overtime multiplier
        self.overtime_mult = QDoubleSpinBox()
        self.overtime_mult.setRange(1.0, 3.0)
        self.overtime_mult.setValue(1.5)
        self.overtime_mult.setSingleStep(0.1)
        
        group_layout.addRow("Tax Rate:", self.tax_rate)
        group_layout.addRow("Insurance Rate:", self.insurance_rate)
        group_layout.addRow("Overtime Multiplier:", self.overtime_mult)
        
        settings_group.setLayout(group_layout)
        settings_layout.addWidget(settings_group)
        
        # Save button
        save_btn = QPushButton("💾 Save Settings")
        save_btn.clicked.connect(self.save_settings)
        settings_layout.addWidget(save_btn)
        settings_layout.addStretch()
        
        settings_scroll.setWidget(settings_widget)
        layout.addWidget(settings_scroll)
        
        return tab
    
    def create_employee_salary_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("💰 My Salary Details")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Current salary card
        salary_card = self.create_stat_card("💵 Current Salary", "R 32,500.00", 
                                          "Basic: R 30,000 | Overtime: R 2,500", "#4a00e0")
        layout.addWidget(salary_card)
        
        # Salary breakdown with scroll
        breakdown_scroll = QScrollArea()
        breakdown_scroll.setWidgetResizable(True)
        
        breakdown_widget = QWidget()
        breakdown_layout = QVBoxLayout(breakdown_widget)
        
        breakdown_text = QTextEdit()
        breakdown_text.setReadOnly(True)
        breakdown_text.setHtml("""
        <h3>November 2024 Salary Details</h3>
        <table style="width:100%">
        <tr><td><b>Basic Salary:</b></td><td>R 30,000.00</td></tr>
        <tr><td><b>Overtime (5 hrs):</b></td><td>R 2,500.00</td></tr>
        <tr><td><b>Gross Salary:</b></td><td>R 32,500.00</td></tr>
        <tr><td><b>Tax (15%):</b></td><td>R 4,875.00</td></tr>
        <tr><td><b>Insurance (5%):</b></td><td>R 1,625.00</td></tr>
        <tr><td><b>Other Deductions:</b></td><td>R 650.00</td></tr>
        <tr><td><b>Total Deductions:</b></td><td>R 7,150.00</td></tr>
        <tr><td><b><font color='#4a00e0'>Net Salary:</font></b></td><td><b><font color='#4a00e0'>R 25,350.00</font></b></td></tr>
        </table>
        """)
        
        breakdown_layout.addWidget(breakdown_text)
        breakdown_scroll.setWidget(breakdown_widget)
        
        layout.addWidget(breakdown_scroll)
        
        # Generate payslip button
        payslip_btn = QPushButton("📋 Generate My Payslip")
        payslip_btn.clicked.connect(self.generate_employee_payslip)
        layout.addWidget(payslip_btn)
        
        return tab
    
    def create_employee_payslip_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("📋 My Payslip")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # Payslip preview with scroll
        preview_scroll = QScrollArea()
        preview_scroll.setWidgetResizable(True)
        
        preview_widget = QWidget()
        preview_layout = QVBoxLayout(preview_widget)
        
        preview_text = QTextEdit()
        preview_text.setReadOnly(True)
        preview_text.setHtml("""
        <div style="text-align:center;">
        <h1 style="color:#4a00e0;">KHOLO PAYROLL SOLUTIONS</h1>
        <h3>PAYSLIP</h3>
        <hr>
        <table style="width:100%; margin:10px 0;">
        <tr><td><b>Employee:</b></td><td>John Doe</td></tr>
        <tr><td><b>Employee ID:</b></td><td>E007</td></tr>
        <tr><td><b>Department:</b></td><td>IT</td></tr>
        <tr><td><b>Period:</b></td><td>November 2024</td></tr>
        <tr><td><b>Payment Date:</b></td><td>28-Nov-2024</td></tr>
        </table>
        <hr>
        <table style="width:100%;">
        <tr><th>Earnings</th><th>Amount</th><th>Deductions</th><th>Amount</th></tr>
        <tr><td>Basic Salary</td><td>R 30,000.00</td><td>Tax</td><td>R 4,875.00</td></tr>
        <tr><td>Overtime</td><td>R 2,500.00</td><td>Insurance</td><td>R 1,625.00</td></tr>
        <tr><td>Allowances</td><td>R 0.00</td><td>Other</td><td>R 650.00</td></tr>
        <tr><td><b>Total Earnings</b></td><td><b>R 32,500.00</b></td><td><b>Total Deductions</b></td><td><b>R 7,150.00</b></td></tr>
        </table>
        <hr>
        <h2 style="color:#4a00e0;">NET PAY: R 25,350.00</h2>
        </div>
        """)
        
        preview_layout.addWidget(preview_text)
        preview_scroll.setWidget(preview_widget)
        
        layout.addWidget(preview_scroll)
        
        # Action buttons
        actions_widget = QWidget()
        actions_layout = QHBoxLayout(actions_widget)
        actions_layout.setSpacing(10)
        
        print_btn = QPushButton("🖨️ Print")
        print_btn.clicked.connect(lambda: QMessageBox.information(self, "Print", "Payslip sent to printer!"))
        
        save_btn = QPushButton("💾 Save PDF")
        save_btn.clicked.connect(lambda: QMessageBox.information(self, "Save", "Payslip saved as PDF!"))
        
        email_btn = QPushButton("📧 Email")
        email_btn.clicked.connect(lambda: QMessageBox.information(self, "Email", "Payslip emailed!"))
        
        actions_layout.addWidget(print_btn)
        actions_layout.addWidget(save_btn)
        actions_layout.addWidget(email_btn)
        actions_layout.addStretch()
        
        layout.addWidget(actions_widget)
        
        return tab
    
    def create_history_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel("📊 Salary History")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4a00e0;")
        layout.addWidget(title_label)
        
        # History table with scroll
        table_scroll = QScrollArea()
        table_scroll.setWidgetResizable(True)
        
        history_table = QTableWidget()
        history_table.setColumnCount(5)
        history_table.setHorizontalHeaderLabels(["Month", "Gross Salary", "Deductions", "Net Salary", "Status"])
        history_table.setRowCount(6)
        history_table.verticalHeader().setDefaultSectionSize(40)
        
        months = ["November 2024", "October 2024", "September 2024", "August 2024", "July 2024", "June 2024"]
        grosses = [32500, 32500, 32000, 32000, 31500, 31500]
        
        for i in range(6):
            deductions = grosses[i] * 0.22  # 22% total deductions
            net = grosses[i] - deductions
            
            history_table.setItem(i, 0, QTableWidgetItem(months[i]))
            history_table.setItem(i, 1, QTableWidgetItem(f"R {grosses[i]:,.2f}"))
            history_table.setItem(i, 2, QTableWidgetItem(f"R {deductions:,.2f}"))
            history_table.setItem(i, 3, QTableWidgetItem(f"R {net:,.2f}"))
            history_table.setItem(i, 4, QTableWidgetItem("✅ Paid"))
        
        history_table.resizeColumnsToContents()
        table_scroll.setWidget(history_table)
        
        layout.addWidget(table_scroll)
        
        return tab
    
    # ==================== BUSINESS LOGIC METHODS ====================
    
    def switch_tab(self):
        sender = self.sender()
        if sender:
            # Uncheck all buttons
            for btn in self.nav_buttons:
                btn.setChecked(False)
            
            # Check the clicked button
            sender.setChecked(True)
            
            # Switch to corresponding tab
            tab_id = sender.property("tab_id")
            tab_index = {"dashboard": 0, "employees": 1, "payroll": 2, 
                        "reports": 3, "payslips": 4, "settings": 5,
                        "salary": 1, "payslip": 2, "history": 3}
            
            if tab_id in tab_index:
                self.content_stack.setCurrentIndex(tab_index[tab_id])
                self.update_stats_layout()  # Update layout when switching tabs
    
    def switch_to_tab(self, tab_name):
        tab_index = {"dashboard": 0, "employees": 1, "payroll": 2, 
                    "reports": 3, "payslips": 4, "settings": 5}
        
        if tab_name in tab_index:
            self.content_stack.setCurrentIndex(tab_index[tab_name])
            
            # Update button states
            for btn in self.nav_buttons:
                if btn.property("tab_id") == tab_name:
                    btn.setChecked(True)
                else:
                    btn.setChecked(False)
            
            self.update_stats_layout()
    
    def load_employee_table(self):
        self.employee_table.setRowCount(len(self.employees))
        for i, emp in enumerate(self.employees):
            self.employee_table.setItem(i, 0, QTableWidgetItem(emp.emp_id))
            self.employee_table.setItem(i, 1, QTableWidgetItem(emp.name))
            self.employee_table.setItem(i, 2, QTableWidgetItem(emp.dept))
            self.employee_table.setItem(i, 3, QTableWidgetItem(emp.position))
            self.employee_table.setItem(i, 4, QTableWidgetItem(f"R {emp.basic_salary:,.2f}"))
            self.employee_table.setItem(i, 5, QTableWidgetItem(str(emp.hours)))
            
            # Action buttons
            action_widget = QWidget()
            action_layout = QHBoxLayout(action_widget)
            action_layout.setContentsMargins(2, 2, 2, 2)
            action_layout.setSpacing(2)
            
            edit_btn = QPushButton("✏️")
            edit_btn.setFixedSize(25, 25)
            edit_btn.setToolTip("Edit")
            edit_btn.clicked.connect(lambda checked, e=emp: self.edit_employee(e))
            edit_btn.setStyleSheet("font-size: 10px;")
            
            delete_btn = QPushButton("🗑️")
            delete_btn.setFixedSize(25, 25)
            delete_btn.setToolTip("Delete")
            delete_btn.setStyleSheet("background-color: #e74c3c; color: white; font-size: 10px;")
            delete_btn.clicked.connect(lambda checked, e=emp: self.delete_employee(e))
            
            action_layout.addWidget(edit_btn)
            action_layout.addWidget(delete_btn)
            
            self.employee_table.setCellWidget(i, 6, action_widget)
        
        self.employee_table.resizeColumnsToContents()
    
    def filter_employees(self):
        search_text = self.search_input.text().lower()
        for i in range(self.employee_table.rowCount()):
            visible = False
            for j in range(6):  # Check all data columns
                item = self.employee_table.item(i, j)
                if item and search_text in item.text().lower():
                    visible = True
                    break
            self.employee_table.setRowHidden(i, not visible)
    
    def add_employee(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("➕ Add New Employee")
        dialog.setMinimumSize(400, 400)
        dialog.setStyleSheet(STYLESHEET)
        
        layout = QVBoxLayout(dialog)
        
        # Scroll area for form
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        
        form_widget = QWidget()
        form_layout = QFormLayout(form_widget)
        form_layout.setSpacing(15)
        form_layout.setContentsMargins(20, 20, 20, 20)
        
        name_input = QLineEdit()
        name_input.setPlaceholderText("Enter full name")
        
        dept_combo = QComboBox()
        dept_combo.addItems(["IT", "HR", "Finance", "Marketing", "Sales", "Operations", "Admin"])
        
        position_input = QLineEdit()
        position_input.setPlaceholderText("Enter position title")
        
        salary_input = QDoubleSpinBox()
        salary_input.setRange(10000, 200000)
        salary_input.setPrefix("R ")
        salary_input.setValue(30000)
        
        hours_input = QDoubleSpinBox()
        hours_input.setRange(20, 80)
        hours_input.setSuffix(" hours/week")
        hours_input.setValue(40)
        
        form_layout.addRow("Full Name:", name_input)
        form_layout.addRow("Department:", dept_combo)
        form_layout.addRow("Position:", position_input)
        form_layout.addRow("Basic Salary:", salary_input)
        form_layout.addRow("Working Hours:", hours_input)
        
        scroll.setWidget(form_widget)
        layout.addWidget(scroll)
        
        # Buttons
        button_widget = QWidget()
        button_layout = QHBoxLayout(button_widget)
        button_layout.setSpacing(10)
        
        save_btn = QPushButton("💾 Save Employee")
        cancel_btn = QPushButton("Cancel")
        
        def save_employee():
            if not name_input.text():
                QMessageBox.warning(dialog, "Error", "Please enter employee name!")
                return
            
            emp_id = f"E{len(self.employees) + 1:03d}"
            new_emp = Employee(
                emp_id, name_input.text(), dept_combo.currentText(),
                position_input.text(), salary_input.value(), hours_input.value()
            )
            
            self.employees.append(new_emp)
            self.db.save_employees(self.employees)
            self.load_employee_table()
            self.update_stats_layout()
            
            QMessageBox.information(dialog, "Success", 
                                  f"Employee {name_input.text()} added successfully!")
            dialog.accept()
        
        save_btn.clicked.connect(save_employee)
        cancel_btn.clicked.connect(dialog.reject)
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addWidget(button_widget)
        
        dialog.exec()
    
    def edit_employee(self, employee):
        dialog = QDialog(self)
        dialog.setWindowTitle(f"✏️ Edit {employee.name}")
        dialog.setMinimumSize(400, 400)
        dialog.setStyleSheet(STYLESHEET)
        
        layout = QVBoxLayout(dialog)
        
        # Scroll area for form
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        
        form_widget = QWidget()
        form_layout = QFormLayout(form_widget)
        form_layout.setSpacing(15)
        form_layout.setContentsMargins(20, 20, 20, 20)
        
        name_input = QLineEdit(employee.name)
        dept_combo = QComboBox()
        dept_combo.addItems(["IT", "HR", "Finance", "Marketing", "Sales", "Operations", "Admin"])
        dept_combo.setCurrentText(employee.dept)
        
        position_input = QLineEdit(employee.position)
        salary_input = QDoubleSpinBox()
        salary_input.setValue(employee.basic_salary)
        salary_input.setPrefix("R ")
        
        hours_input = QDoubleSpinBox()
        hours_input.setValue(employee.hours)
        hours_input.setSuffix(" hours/week")
        
        form_layout.addRow("Full Name:", name_input)
        form_layout.addRow("Department:", dept_combo)
        form_layout.addRow("Position:", position_input)
        form_layout.addRow("Basic Salary:", salary_input)
        form_layout.addRow("Working Hours:", hours_input)
        
        scroll.setWidget(form_widget)
        layout.addWidget(scroll)
        
        # Buttons
        button_widget = QWidget()
        button_layout = QHBoxLayout(button_widget)
        button_layout.setSpacing(10)
        
        save_btn = QPushButton("💾 Update")
        cancel_btn = QPushButton("Cancel")
        
        def update_employee():
            employee.name = name_input.text()
            employee.dept = dept_combo.currentText()
            employee.position = position_input.text()
            employee.basic_salary = salary_input.value()
            employee.hours = hours_input.value()
            
            self.db.save_employees(self.employees)
            self.load_employee_table()
            self.update_stats_layout()
            
            QMessageBox.information(dialog, "Success", "Employee updated successfully!")
            dialog.accept()
        
        save_btn.clicked.connect(update_employee)
        cancel_btn.clicked.connect(dialog.reject)
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addWidget(button_widget)
        
        dialog.exec()
    
    def delete_employee(self, employee):
        reply = QMessageBox.question(self, 'Confirm Delete', 
                                    f'Are you sure you want to delete {employee.name}?',
                                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            self.employees = [e for e in self.employees if e.emp_id != employee.emp_id]
            self.db.save_employees(self.employees)
            self.load_employee_table()
            self.update_stats_layout()
            QMessageBox.information(self, "Deleted", f"{employee.name} has been removed.")
    
    def refresh_employees(self):
        self.employees = self.db.load_employees()
        self.load_employee_table()
        self.update_stats_layout()
        QMessageBox.information(self, "Refreshed", "Employee list has been refreshed.")
    
    def process_payroll(self):
        if not self.employees:
            QMessageBox.warning(self, "Error", "No employees to process!")
            return
        
        self.payroll_table.setRowCount(len(self.employees))
        self.salary_records = []
        
        total_gross = 0
        total_tax = 0
        total_deductions = 0
        total_net = 0
        
        for i, emp in enumerate(self.employees):
            # Calculate overtime
            regular_hours = min(emp.hours, 40)
            overtime_hours = max(0, emp.hours - 40)
            hourly_rate = emp.basic_salary / 160  # 4 weeks * 40 hours
            overtime_pay = overtime_hours * hourly_rate * 1.5
            
            # Calculate gross
            gross = emp.basic_salary + overtime_pay
            
            # Calculate deductions (using default rates)
            tax = gross * 0.15
            insurance = gross * 0.05
            other = gross * 0.02
            total_deduct = tax + insurance + other
            
            # Calculate net
            net = gross - total_deduct
            
            # Add to totals
            total_gross += gross
            total_tax += tax
            total_deductions += total_deduct
            total_net += net
            
            # Add to table
            self.payroll_table.setItem(i, 0, QTableWidgetItem(emp.name))
            self.payroll_table.setItem(i, 1, QTableWidgetItem(f"R {emp.basic_salary:,.2f}"))
            self.payroll_table.setItem(i, 2, QTableWidgetItem(str(emp.hours)))
            self.payroll_table.setItem(i, 3, QTableWidgetItem(f"R {overtime_pay:,.2f}"))
            self.payroll_table.setItem(i, 4, QTableWidgetItem(f"R {gross:,.2f}"))
            self.payroll_table.setItem(i, 5, QTableWidgetItem(f"R {tax:,.2f}"))
            self.payroll_table.setItem(i, 6, QTableWidgetItem(f"R {total_deduct:,.2f}"))
            self.payroll_table.setItem(i, 7, QTableWidgetItem(f"R {net:,.2f}"))
            
            # Store record
            self.salary_records.append({
                'emp_id': emp.emp_id,
                'name': emp.name,
                'gross': gross,
                'net': net,
                'date': datetime.now().strftime("%B %Y")
            })
        
        self.payroll_table.resizeColumnsToContents()
        
        # Show summary
        summary = f"""
        ✅ Payroll Processed Successfully!
        
        📊 Summary for {datetime.now().strftime('%B %Y')}:
        
        • Total Employees: {len(self.employees)}
        • Total Gross Salary: R {total_gross:,.2f}
        • Total Tax: R {total_tax:,.2f}
        • Total Deductions: R {total_deductions:,.2f}
        • Total Net Pay: R {total_net:,.2f}
        
        💰 Average Net Salary: R {total_net/len(self.employees):,.2f}
        """
        
        QMessageBox.information(self, "Payroll Complete", summary)
        self.update_stats_layout()
    
    def generate_all_payslips(self):
        if not self.salary_records:
            QMessageBox.warning(self, "Warning", "Please process payroll first!")
            return
        
        QMessageBox.information(self, "Payslips Generated", 
                              f"✅ {len(self.salary_records)} payslips generated successfully!")
    
    def generate_selected_report(self):
        if not self.report_list.currentItem():
            QMessageBox.warning(self, "Error", "Please select a report type!")
            return
        
        report_type = self.report_list.currentItem().text()
        
        if "Monthly" in report_type:
            report = self.generate_monthly_report()
        elif "Department" in report_type:
            report = self.generate_department_report()
        elif "Salary Distribution" in report_type:
            report = self.generate_salary_report()
        else:
            report = "Report generation not implemented yet."
        
        self.report_display.setText(report)
    
    def generate_monthly_report(self):
        total_salary = sum(e.basic_salary for e in self.employees)
        
        report = f"""
        ===================================================
                      MONTHLY PAYROLL REPORT
        ===================================================
        
        Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
        Period: {datetime.now().strftime('%B %Y')}
        
        📊 EXECUTIVE SUMMARY:
        • Total Employees: {len(self.employees)}
        • Total Monthly Salary: R {total_salary:,.2f}
        • Average Salary: R {total_salary/len(self.employees):,.2f}
        
        ---------------------------------------------------
        DEPARTMENT BREAKDOWN:
        """
        
        dept_data = {}
        for emp in self.employees:
            if emp.dept not in dept_data:
                dept_data[emp.dept] = {'count': 0, 'total': 0}
            dept_data[emp.dept]['count'] += 1
            dept_data[emp.dept]['total'] += emp.basic_salary
        
        for dept, data in dept_data.items():
            avg = data['total'] / data['count']
            report += f"\n  {dept.upper()}:"
            report += f"\n    • Employees: {data['count']}"
            report += f"\n    • Total Salary: R {data['total']:,.2f}"
            report += f"\n    • Average: R {avg:,.2f}"
        
        report += f"""
        
        ---------------------------------------------------
        SALARY DISTRIBUTION:
        • Highest: R {max(e.basic_salary for e in self.employees):,.2f}
        • Lowest: R {min(e.basic_salary for e in self.employees):,.2f}
        • Median: R {sorted([e.basic_salary for e in self.employees])[len(self.employees)//2]:,.2f}
        
        ---------------------------------------------------
        RECOMMENDATIONS:
        1. Review overtime hours
        2. Consider performance bonuses
        3. Plan for upcoming salary reviews
        
        ===================================================
                      END OF REPORT
        ===================================================
        """
        
        return report
    
    def generate_department_report(self):
        dept_data = {}
        for emp in self.employees:
            if emp.dept not in dept_data:
                dept_data[emp.dept] = {'count': 0, 'total': 0, 'hours': 0}
            dept_data[emp.dept]['count'] += 1
            dept_data[emp.dept]['total'] += emp.basic_salary
            dept_data[emp.dept]['hours'] += emp.hours
        
        report = f"""
        ===================================================
                DEPARTMENT-WISE ANALYSIS REPORT
        ===================================================
        
        Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
        
        📊 DEPARTMENT PERFORMANCE:
        """
        
        for dept, data in dept_data.items():
            avg_salary = data['total'] / data['count']
            avg_hours = data['hours'] / data['count']
            overtime = max(0, avg_hours - 40)
            
            report += f"""
        ---------------------------------------------------
        {dept.upper()} DEPARTMENT:
        • Employees: {data['count']}
        • Total Monthly Cost: R {data['total']:,.2f}
        • Average Salary: R {avg_salary:,.2f}
        • Average Hours/Week: {avg_hours:.1f}
        • Average Overtime: {overtime:.1f} hours
        • Cost per Employee: R {data['total']/data['count']:,.2f}
            """
        
        report += """
        
        ===================================================
                      END OF REPORT
        ===================================================
        """
        
        return report
    
    def generate_salary_report(self):
        salaries = [e.basic_salary for e in self.employees]
        
        report = f"""
        ===================================================
                SALARY DISTRIBUTION REPORT
        ===================================================
        
        Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
        Total Employees: {len(self.employees)}
        
        📊 SALARY STATISTICS:
        • Highest Salary: R {max(salaries):,.2f}
        • Lowest Salary: R {min(salaries):,.2f}
        • Average Salary: R {sum(salaries)/len(salaries):,.2f}
        • Total Monthly Cost: R {sum(salaries):,.2f}
        
        ---------------------------------------------------
        SALARY RANGES:
        """
        
        ranges = {
            "Below R 25,000": 0,
            "R 25,000 - R 35,000": 0,
            "R 35,000 - R 45,000": 0,
            "Above R 45,000": 0
        }
        
        for salary in salaries:
            if salary < 25000:
                ranges["Below R 25,000"] += 1
            elif salary < 35000:
                ranges["R 25,000 - R 35,000"] += 1
            elif salary < 45000:
                ranges["R 35,000 - R 45,000"] += 1
            else:
                ranges["Above R 45,000"] += 1
        
        for range_name, count in ranges.items():
            percentage = (count / len(salaries)) * 100
            report += f"\n  {range_name}: {count} employees ({percentage:.1f}%)"
        
        report += """
        
        ---------------------------------------------------
        RECOMMENDATIONS:
        1. Consider salary adjustments for lower ranges
        2. Review compensation structure
        3. Benchmark against industry standards
        
        ===================================================
                      END OF REPORT
        ===================================================
        """
        
        return report
    
    def view_payslip(self):
        if not self.payslip_list.currentItem():
            QMessageBox.warning(self, "Error", "Please select a payslip!")
            return
        
        selected = self.payslip_list.currentItem().text()
        QMessageBox.information(self, "View Payslip", f"Viewing payslip for:\n\n{selected}")
    
    def print_payslip(self):
        if not self.payslip_list.currentItem():
            QMessageBox.warning(self, "Error", "Please select a payslip!")
            return
        
        selected = self.payslip_list.currentItem().text()
        QMessageBox.information(self, "Print", f"Printing payslip for:\n\n{selected}")
    
    def export_payslip(self):
        QMessageBox.information(self, "Export", "Payslip exported to PDF successfully!")
    
    def generate_report(self):
        self.switch_to_tab("reports")
        self.generate_selected_report()
    
    def save_settings(self):
        QMessageBox.information(self, "Settings Saved", 
                              f"Settings updated:\n\n"
                              f"Tax Rate: {self.tax_rate.value()}%\n"
                              f"Insurance Rate: {self.insurance_rate.value()}%\n"
                              f"Overtime Multiplier: {self.overtime_mult.value()}x")
    
    def generate_employee_payslip(self):
        QMessageBox.information(self, "Payslip Generated", 
                              "Your payslip has been generated and is available for download!")
    
    def logout(self):
        reply = QMessageBox.question(self, 'Confirm Logout', 
                                    'Are you sure you want to logout?',
                                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            self.close()

# ==================== MAIN EXECUTION ====================
def main():
    app = QApplication(sys.argv)
    
    # Set application font
    font = QFont("Segoe UI", 9)
    app.setFont(font)
    
    # Show login dialog
    login = FancyLogin()
    if login.exec() == QDialog.DialogCode.Accepted:
        # Create and show main window
        window = FancyPayrollSystem(login.user_role)
        window.show()
        sys.exit(app.exec())

if __name__ == "__main__":
    main()