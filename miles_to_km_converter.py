#MILES TO KM

CONVERSION_FACTOR = 1.60934
from tkinter import *

window = Tk()#creating the GUI space
window.title("Miles To Km Converter")#naming the GUI space
window.minsize(width=300, height=100)#minimum size of the GUI space
window.config(padx=20, pady=20)


#ENTRY:
input = Entry(width=10)
#add some text to begin with
input.insert(END,string="0")
#input.pack()
input.grid(column=2, row=1)
#print(input.get())

#label1 miles
my_label = Label(text="Miles", font=("Arial", 12, "bold"))
#my_label.pack()#it makes the text show on the GUI and its placed in the top middle of it
my_label.grid(column=3, row=1)


#label2 is equal to
my_label = Label(text="is equal to", font=("Arial", 12, "bold"))
#my_label.pack()#it makes the text show on the GUI and its placed in the top middle of it
my_label.grid(column=1, row=2)


#label3 the calculated figure
my_label_2 = Label(text="0", font=("Arial", 12))
#my_label.pack()#it makes the text show on the GUI and its placed in the top middle of it
my_label_2.grid(column=2, row=2)



#label4 km
my_label = Label(text="Km", font=("Arial", 12, "bold"))
#my_label.pack()#it makes the text show on the GUI and its placed in the top middle of it
my_label.grid(column=3, row=2)


#button:
def button_clicked():
    print("I got clicked")
    miles = float(input.get())
    km = miles * CONVERSION_FACTOR
    my_label_2.config(text=f"{km: .2f}")

button = Button(text="Calculate", command=button_clicked)
#button.pack()
button.grid(column=2, row=3)

























window.mainloop()