from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QMessageBox, QRadioButton, QHBoxLayout, QGroupBox
from random import shuffle

class Question():
    def __init__(self, q, r, w1, w2, w3):
        self.question = q
        self.right_answer = r
        self.wrong1 = w1
        self.wrong2 = w2
        self.wrong3 = w3

questions_list = []
q = Question('Which nationality does not exist?','Chulyms','Enets','Smurfs','Aleuts')
q2 = Question('Apa nama senjata Raiden Ei?','the Musou no Hitotachi','Engulfing Lightning','Thundering Pulse','Haran Geppaku Futsu')
q3 = Question('Planet apa Trailblazer pertama kunjungi?','Jarilo-VI','Penacony','Earth','Sigonia-IV')

questions_list.append(q)
questions_list.append(q2)
questions_list.append(q3)


app = QApplication([])
mainwindow = QWidget()

mainwindow.setWindowTitle('Memory Card')
question = QLabel('Which nationality does not exist?')
opsi = QGroupBox('Answer options')
buton1 = QRadioButton('Enets')
buton2 = QRadioButton('Smurfs')
buton3 = QRadioButton('Chulyms')
buton4 = QRadioButton('Aleuts')
button  = QPushButton('Answer')

layoutmain = QVBoxLayout()
l_answer = QHBoxLayout()
LayoutH1 = QHBoxLayout()
LayoutH2 =QHBoxLayout()
LayoutH2_1 = QVBoxLayout()
LayoutH2_2 = QVBoxLayout()
LayoutH3= QHBoxLayout()
LayoutH4 = QVBoxLayout()

LayoutH1.addWidget(question, alignment=Qt.AlignCenter)

LayoutH2_1.addWidget(buton1, alignment=Qt.AlignCenter)
LayoutH2_1.addWidget(buton2, alignment=Qt.AlignCenter)

LayoutH2_2.addWidget(buton3, alignment=Qt.AlignCenter)
LayoutH2_2.addWidget(buton4, alignment=Qt.AlignCenter)

l_answer.addLayout(LayoutH2_1)
l_answer.addLayout(LayoutH2_2)
opsi.setLayout(l_answer)
LayoutH2.addWidget(opsi)

LayoutH4.addWidget(button, alignment=Qt.AlignCenter)

result_layout = QVBoxLayout()
result = QLabel('correct / incorrect')  #change later
answer = QLabel('answer')
result_layout.addWidget(result,alignment=Qt.AlignLeft)
result_layout.addWidget(answer,alignment=Qt.AlignCenter)
answerbox = QGroupBox()
answerbox.setLayout(result_layout)
LayoutH2.addWidget(answerbox)
answerbox.hide()

layoutmain.addLayout(LayoutH1)
layoutmain.addLayout(LayoutH2,stretch=2)
layoutmain.addLayout(LayoutH3,stretch=2)
layoutmain.addLayout(LayoutH4)
mainwindow.setLayout(layoutmain)

mainwindow.setLayout(layoutmain)

def show_question():
    opsi.show()
    question.show()
    answerbox.hide()
    button.setText('Answer')

def show_result(res):
    opsi.hide()
    question.hide()
    result.setText(res)
    answerbox.show() 
    button.setText('Next question')

answer = [buton1,buton2,buton3,buton4]

def ask(q:Question):
    shuffle(answer)
    answer[0].setText(q.right_answer)
    answer[1].setText(q.wrong1)
    answer[2].setText(q.wrong2)
    answer[3].setText(q.wrong3)

    question.setText(q.question)
    show_question()
    
def check_answer():
    if answer[0].isChecked():
        show_result('Correct')
    else:
        show_result('Incorrect')

def next_question():
    mainwindow.cur_question =+1
    if mainwindow.cur_question >= len(questions_list):
        mainwindow.cur_question = 0
    q = questions_list[mainwindow.cur_question]
    ask(q)

def click_ok():
    if button.text() == 'Answer':
        check_answer()
    else:
        next_question()

mainwindow.cur_question = -1
button.clicked.connect(click_ok) 
next_question()

mainwindow.show()
app.exec_()