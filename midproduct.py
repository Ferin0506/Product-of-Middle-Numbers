num= int(input("Please enter a number: "))
t=num

numLEN=0

while t>0:
    numLEN = numLEN + 1
    t=int(t/10)

if numLEN>=4:
    numLEN = int(numLEN/2)
    chk=0
    while num>0:
        rem= num%10 
        if chk==numLEN:
            midONE=rem
        elif chk==(numLEN-1):
            midTWO = rem
        num = int(num/10)
        chk=chk + 1
    prod = midONE*midTWO

    print("\nProduct of Mid Digits (" +str(midONE)+ "*" +str(midTWO)+ ")= ", prod)

else:
    print("\nIt's not a 4 or more that a 4 digit number!")