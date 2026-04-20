#License-Violation-Checker

name=input("Enter your name")
invoice=int(input("Enter your total invoices"))
fine=int(input("Enter your total fine on this vehicle"))
print("Your name is:",name,"Your total invoices are:",invoice,"And Your total fine is:",fine)
if invoice>=5 or fine>=5000:
    print("Your lisence should be seized")
else:
    print("WARNING")