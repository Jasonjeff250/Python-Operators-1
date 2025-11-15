#total amount
amount=int(input("Enter the total amount:"))
#denomination-notes in a note
note_1=amount//100
note_2=(amount%100)//200
note_3=((amount%100)%200)//500
print(f"The number of 100 notes in {amount} is:",note_1)
print(f"The number of 200 notes in {amount} is:",note_2)
print(f"The number of 500 notes in {amount} is:",note_3)