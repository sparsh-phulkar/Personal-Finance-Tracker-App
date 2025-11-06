import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton, QListWidget, QLineEdit
from PyQt5.QtGui import QFont

# Simple finance tracker data
expenses = []

def add_expense():
    text = input_box.text().strip()
    if text:
        try:
            # Expect input like: Food 200
            category, amount = text.split()
            amount = float(amount)
            expenses.append((category.capitalize(), amount))

            chat_list.addItem(f"💬 You: {category.capitalize()} ₹{amount}")

            # Simple reaction based on expense
            if amount > 1000:
                chat_list.addItem("😲 Woah! That was a big spend!")
            else:
                chat_list.addItem("🙂 Got it! Noted down.")

            input_box.clear()
        except:
            chat_list.addItem("⚠️ Please use format: Category Amount (e.g., Food 250)")

def show_summary():
    if not expenses:
        chat_list.addItem("🤔 No expenses recorded yet.")
        return

    summary = {}
    for cat, amt in expenses:
        summary[cat] = summary.get(cat, 0) + amt

    chat_list.addItem("📊 Expense Summary:")
    for cat, amt in summary.items():
        chat_list.addItem(f"{cat}: ₹{amt}")

# PyQt5 GUI
app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("💰 MoneyMate - Personal Finance Tracker")
window.setGeometry(100, 100, 400, 600)

layout = QVBoxLayout()

# Avatar & Greeting
greeting = QLabel("👋 Hi! I'm MoneyMate, your finance buddy.")
greeting.setFont(QFont("Arial", 14))
layout.addWidget(greeting)

# Chat list
chat_list = QListWidget()
layout.addWidget(chat_list)

# Input box
input_box = QLineEdit()
input_box.setPlaceholderText("Enter expense like: Food 250")
layout.addWidget(input_box)

# Buttons
add_button = QPushButton("Add Expense")
add_button.clicked.connect(add_expense)
layout.addWidget(add_button)

summary_button = QPushButton("Show Summary")
summary_button.clicked.connect(show_summary)
layout.addWidget(summary_button)

window.setLayout(layout)
window.show()
sys.exit(app.exec_())
