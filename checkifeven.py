def CheckIfEven(input):
	if int(input) % 2 == 0:
		print("The number " + str(input) + " is even!")
	else:
		print("The number " + str(input) + " is odd!")



while True:
	detector = input("Enter a number, type Exit to exit: ")
	if detector == "Exit":
		break
	else:
		CheckIfEven(detector)
	
