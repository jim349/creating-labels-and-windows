#pack(to gather all tools and information on a single direction eg. left,right,up,down)
#place(to set its direction and pace it where you want on the windows)
#grid(uses rows and column for placing each widgit
from tkinter import *

window = Tk()#creating the GUI space
window.title("My First GUI Program")#naming the GUI space
window.minsize(width=500, height=300)#minimum size of the GUI space

#creating a label
my_label = Label(text="I am a Label", font=("Arial", 24, "bold"))
#my_label.pack()#it makes the text show on the GUI and its placed in the top middle of it
my_label.grid(column=0, row=0)
my_label["text"]= "New Text"
#OR
my_label.config(text="New Text")
#button:
def button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label.config(text=new_text)

button = Button(text="Click Me", command=button_clicked)
#button.pack()
button.grid(column=1, row=1)



#ENTRY:
input = Entry(width=30)
#add some text to begin with
input.insert(END,string="email:")
#input.pack()
input.grid(column=2, row=2)
print(input.get())

#text
# text = Text(height=5, width=30)
# #puts cursor in texbox.
# text.focus()
# #add some text to begin with
# text.insert(END, "Example of multi-line text entry.")
# #get's current value in textbox at line 1, character 0
# print(text.get("1.0", END))
# text.pack()
#
# #spinbox
# def spinbox_used():
#     #gets current value in spinbox
#     print(spinbox.get())
# spinbox= Spinbox(from_=0, to=10, width=5, command=spinbox_used)
# spinbox.pack()
#
# #scale
# #called with current scale value
# def scale_used(value):
#     print(value)
# scale= Scale(from_=0, to=100, command=scale_used)
# scale.pack()
#
#
# #checkbutton
# def checkbutton_used():
#     #prints 1 if button is checked, 0 if its not
#     print(checked_state.get())
# checked_state= IntVar()
# checkbutton= Checkbutton(text="Is On", variable=checked_state, command=checkbutton_used)
# checked_state.get()
# checkbutton.pack()
#
#
# #radiobutton
# def radio_used():
#     print(radio_state.get())
# #variable to hold on to which radio value is checked
# radio_state = IntVar()
# radiobutton1 = Radiobutton(text="Option1",value=1, variable=radio_state, command=radio_used)
# radiobutton2 = Radiobutton(text="Option2",value=2, variable=radio_state, command=radio_used)
# radiobutton1.pack()
# radiobutton2.pack()
#
# #listbox
# def listbox_used(event):
#     #gets current selection from listbox
#     print(listbox.get(listbox.curselection()))
#
# listbox = Listbox(height=5)
# fruits = ["Apple", "Pear", "Orange", "Mango", "Banana"]
# for item in fruits:
#     listbox.insert(fruits.index(item), item)
# listbox.bind("<<ListboxSelect>>", listbox_used)
# listbox.pack()

#new button
def new_button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label.config(text=new_text)

new_button = Button(text="Extras", command=button_clicked)
#button.pack()
new_button.grid(column=3, row=0)







window.mainloop()