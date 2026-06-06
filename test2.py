y=int(input("Enter the year to check:"))
if  (y%4==0 and y%100!=0) or (y%400==0):
	print("\nThe entered year is a leap year!!!")
else:
	print("\nNot a leap year")
