from tkinter import *
import random

root=Tk()
root.title("Memorry Game")
root.geometry("500x400")

root.config(bg="lightblue")

class MemoryGame:
    def __init__(self,master,):
        self.master=master
        self.score=0
        self.list1=[1,2,3,4,5]
        self.label=Label(text="Memmory power game",font=("Arial",32,"bold"))
        self.label.pack()
        self.score_label=Label(text="Score=0")
        self.score_label.pack()
        self.number_label=Label(text="Rember this :"+self.number)
        self.number_label.pack()
        self.message_label=Label("Memorixe the number")
        self.message_label.pack()
        self.btn=Button(master,text="1")
        self.btn2=Button(master,text="2")
        self.btn3=Button(master,text="3")
        self.btn4=Button(master,text="4")
        self.btn5=Button(master,text="5",command=check_answer(number))
    def check_answer(self,number):
        clicked_number=
        stored_number=
        if clicked_number==stored_number:
            self.score
