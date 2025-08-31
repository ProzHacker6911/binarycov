choice = str(input("Enter:\n""Y"" for binary to decimal\n""N"" for decimal to binary\n: "))
if choice == "Y":
    binary = str(input("Enter your binary number: "))
    print("Decimal:", int(binary, 2))
elif choice == "N":
    decimal = int(input("Enter your decimal number: "))
    print("Binary:", bin(decimal)[2:])
else:
    print("Please only enter ""Y"" or ""N")