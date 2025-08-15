from tkinter import *
#[Online][https://mylms.vossie.net/mod/book/view.php?id=416918&chapterid=704831]Accessed[15 March 2024]

frame = Tk()
frame.title("Income Tax Calculator")

Label(frame, text="Please enter your income:").grid(row=0, column=0)
incomeEntry = Entry(frame)
incomeEntry.grid(row=0, column=1)

Label(frame, text="Monthly/Yearly:").grid(row=1, column=0, pady=15)
periodEntry = Entry(frame)
#[Online][https://mylms.vossie.net/mod/book/view.php?id=416918&chapterid=704838]Accessed[15 March 2024]
periodEntry.grid(row=1, column=1)

def calculateTax():
    income = float(incomeEntry.get())
    period = periodEntry.get()

    if period =='Monthly':
        yearlyIncome = income * 12
    else:
        yearlyIncome = income

    if yearlyIncome <= 237100:
        tax = 0.18 * yearlyIncome
    elif yearlyIncome <= 370500:
        tax = 42678 + 0.26 * (yearlyIncome -237100)
    elif yearlyIncome <= 512800:
        tax = 77362 + 0.31 * (yearlyIncome -370500)
    elif yearlyIncome <= 673000:
        tax = 121475 + 0.36 * (yearlyIncome -512800)
    elif yearlyIncome <= 857900:
        tax = 179147 + 0.39 * (yearlyIncome -673000)
    elif yearlyIncome <= 1817000:
        tax = 251258 + 0.41 * (yearlyIncome -857900)
    else:
        tax = 644489 + 0.45 * (yearlyIncome -1817000)

    taxLabel.config(text=f"Income Tax: {tax}")

calButton = Button(frame, text="Calculate Income Tax", command=calculateTax)
#[online][https://mylms.vossie.net/mod/book/view.php?id=416918&chapterid=704832]Accessed[24 March 2024]
calButton.grid(row=2, columnspan=2, pady=5, sticky=W,padx=10)
taxLabel=Label(frame, text="Income Tax")
taxLabel.grid(row=3, column=1,)

frame.mainloop()
