vehicle_number=""
service=""
cost=0
updated_cost=0
next_service=""
while True:
    print("VEHICLE SERVICE MANAGEMENT")
    print("1.Enter Vehicle Service Details")
    print("2.Show Vehicle Service Details")
    print("3.Update Vehicle Service Details")
    print("4.Calculate Total Cost")
    print("5.Exit")

    choice=input("Enter Your Choice:")

    if choice == "1":
        vehicle_number=input("Enter Vehicle Number: ")
        service=input("Enter Service Name: ")
        cost=float(input("Enter Service Cost: "))
        next_service=input("Enter Next Service Date: ")
        print("Service Details Saved")

    elif choice == "2":
        if vehicle_number == "":
            print("No vehicle details available.")
        else:
            print("VEHICLE SERVICE DETAILS")
            print("Vehicle Number:",vehicle_number)
            print("Service:",service)
            print("Service Cost: Rs.",cost)
            print("Next Service:",next_service)

    elif choice == "3":
        if vehicle_number == "":
            print("No Service Details Available.")
        else:
            service=input("Enter Updated Service: ")
            updated_cost=float(input("Enter Updated Service Cost: "))
            next_service=input("Enter Updated Service Date: ")
            print("Service Details Updated")

    elif choice == "4":
        if vehicle_number == "":
            print("No Vehicle Details Available.")
        else:
            total_cost=cost+updated_cost
            print("COST DETAILS")
            print("Original Cost:Rs.",cost)
            print("Updated Cost:Rs.",updated_cost)
            print("Total Cost:Rs.",total_cost)

    elif choice == "5":
        print("Vehicle Service Details Closed")
        break

    else:
        print("Invalid choice")
