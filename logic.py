while True:

    print("\nPattern Generator and Number Analyzer")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    choice = input("Enter your choice: ")

    # 👉 OPTION 1 — Pattern
    if choice == "1":
        n = int(input("Enter number of rows: "))

        print("Pattern:")
        for i in range(1, n + 1):
            print("*" * i)

    # 👉 OPTION 2 — Range Analysis
    elif choice == "2":
        start = int(input("Enter start number: "))
        end = int(input("Enter end number: "))

        total = 0

        for num in range(start, end + 1):
            if num % 2 == 0:
                print("Number", num, "is Even")
            else:
                print("Number", num, "is Odd")

            total = total + num

        print("Sum from", start, "to", end, "is:", total)

    # 👉 OPTION 3 — Exit
    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Wrong choice!")