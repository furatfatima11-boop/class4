amount = int(input("enter the amount for the widthdrawl:"))
note1 = amount // 100
note2 = (amount % 100) // 50
note3 = ((amount % 100) % 50) // 10
print("the note of 100 ruppees",note1)
print("the note of 50 ruppees", note2)
print("the note of 10 ruppees",note3)