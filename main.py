bill= 399.99

print("your bill is " , bill)

amount_payed=float(input("payment:"))
amount_due= amount_payed - bill
amount_remaining= bill - amount_payed

if amount_due==0:
    print("Your bill has been fulfilled")
elif amount_payed>bill:
    print("Your change is ", amount_due)
elif amount_remaining>0:
    print("you still owe ", amount_remaining)