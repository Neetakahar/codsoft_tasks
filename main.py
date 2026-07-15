import tkinter
import string
import random

def generatePassword():
    length = int(passwordLength.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    passwordEntry.config(state='normal')
    passwordEntry.delete(0, tkinter.END)
    passwordEntry.insert(0, password)
    passwordEntry.config(state='disabled')

root = tkinter.Tk()
root.title("Password Generator- By: NEETA KAHAR")
root.geometry("400x300")
root.resizable(False, False)
root.configure(bg="darkblue")

lenghtLable = tkinter.Label(root, text="Password Length: ", bg="darkblue", fg="white")
lenghtLable.grid(row=0, column=0, padx=50, pady=10)

passwordLength = tkinter.Entry(root)
passwordLength.grid(row=1, column=0, padx=50, pady=10)

generateButton = tkinter.Button(root, text="Generate Password",bd=1, bg="green", fg="white", command=generatePassword)
generateButton.grid(row=2, column=0, padx=50, pady=20)

passwordEntry = tkinter.Entry(root,width=50,state ='disabled')
passwordEntry.grid(row=3, column=0, padx=50, pady=10)

root.mainloop()