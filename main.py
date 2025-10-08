print("Count the notes")

amount = int(input("Enter the amount: "))
             
n2000 = amount // 2000
amount = amount % 2000

n500 = amount // 500
amount = amount % 500

n100 = amount // 100
amount = amount % 100

print("2000 Rs notes:", n2000)
print("500 Rs notes:", n500)
print("100 Rs notes:", n100)             