

import questions_storage


import random
from typing import List
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QWidget,
    QVBoxLayout,
    QPushButton,
)

from PySide6.QtGui import (
    QFont,
)


app = QApplication([])

window = QWidget()
layout = QVBoxLayout()

window.setLayout(layout)
window.setWindowTitle("zuff's question randomizer")
window.show()
window.resize(1080, 720)

font1 = QFont()
font1.setPointSize(14)

answer_streak = 0

button1 = QPushButton(f"Lock in\n(89 Questions in total)")
layout.addWidget(button1)

def ask_question():
    question = random.choice(questions_storage.ALL_QUESTIONS_LIST)
    display_question(question)

button1.clicked.connect(ask_question)

def clear_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget:
            widget.deleteLater()
            
def make_display_label(text):
    label = QLabel(text)
    label.setFont(font1)
    layout.addWidget(label)
    return label

def display_question(
    question
):
    clear_layout(layout)
    
    make_display_label(f"Current Streak: {answer_streak}")
    
    correct_answer = None
    option_letters = ["A", "B", "C", "D", "E"]
    options_randomized = random.sample(question.options, 5)
    
    make_display_label(question.question)
    
    for index, letter in enumerate(option_letters):
        make_display_label(f"{letter}. {options_randomized[index]}")
    
        if options_randomized[index] == question.answer:
            correct_answer = letter

    def correct_answer_pressed():
        clear_layout(layout)
        
        global answer_streak
        answer_streak = answer_streak + 1
        
        make_display_label(f"Current Streak: {answer_streak}")
        make_display_label("Correct answer!!!")
        
        button1 = QPushButton("another question")
        button1.setFont(font1)
        layout.addWidget(button1)
        button1.clicked.connect(ask_question)
        
        
    def wrong_answer_pressed():
        clear_layout(layout)
        
        global answer_streak
        answer_streak = 0
        
        make_display_label(f"Current Streak: {answer_streak}\nStreak Lost.")
        make_display_label("wrong answer :(")
        
        button_ask = QPushButton("another question")
        button_ask.setFont(font1)
        layout.addWidget(button_ask)
        button_ask.clicked.connect(ask_question)


    for index, letter in enumerate(option_letters):
        button_option = QPushButton(letter)
        button_option.setFont(font1)
        layout.addWidget(button_option)
        if letter == correct_answer:
            button_option.clicked.connect(correct_answer_pressed)
        else:
            button_option.clicked.connect(wrong_answer_pressed)


app.exec()