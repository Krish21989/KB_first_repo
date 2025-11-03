#Name-Krish Bansal
#Enrollment no -2502140033
ride_request=[{"rider_name":"omega","start_location":"ahmedabad","end_location":"surat","preferred_time":"8","no_of_passengers":"7"},{"rider_name":"Mohan","start_location":"Hisar","end_location":"Sonipat","preferred_time":"9","no_of_passengers":"5"}]
driver_info={'1':{'driver_name':'Rahul','vehicle_capacity':'8','current_location':'Ahmedabad','available_routes':'Gujarat'},'2':{'driver_name':'Alpha','vehicle_capacity':'8','current_location':'Ludhiana','available_routes':'Punjab'}}
unique_loc={"Noida","gaziabad"} #Just took them randomly
matched_rides=[]
def passcheck():
    print("========Pool Ride Planner=========")
    pwd=input("Enter your password to proceed: ")
    if pwd=="Ride@123":
        print("Password is correct now you can proceed:")
        return True
    else:
        print("Wrong password please try again")
        return False
def displaymenu():
    print("=======Main Menu========")
    print("1.Add Request")
    print("2.Modify Request")
    print("3.Delete Request")
    print("4.Add Driver")
    print("5.Modify Driver")
    print("6.Delete Driver")
    print("7.Search")
    print("8.Show reports")
    print("9.Match Routes")
    print("10.Exit")
    print("--------------------------")
def add_ride_request():
    new_name=input("Please enter new rider name:")
    new_start_loc=input("Please enter new start location:")
    new_end_loc=input("Please enter new end location:")
    new_time=input("Please enter new preferred time:")
    new_passenger=input("Please enter new no of passengers:")
    ride_request.append({'rider_name':new_name,'start_location':new_start_loc,'end_location':new_end_loc,'preferred_time':new_time,'no_of_passengers':new_passenger})
    print("Request has been successfully updated")
def modify_ride_request():
    name=input("Please enter the rider name to proceed :")
    for ride in ride_request:
        if ride['rider_name']==name:
            print(f'Current details are : {ride}')
            ride['rider_name']=input("Please enter new name:")
            ride['start_location']=input("Please enter new start location:")
            ride['end_location']=input("Please enter new end location:")
            ride['preferred_time']=input("Please enter new preferred time:")
            ride['no_of_passengers']=input("Please enter new no of passengers:")
            print(f"Updated details are: {ride}")
            return
    print("Rider not found")
def delete_Request():
    name=input("Enter a na me to delete its data:")
    i=0
    while i<len(ride_request):
        if ride_request[i]['rider_name']==name:
            print("Rider found")
            ride_request.remove(ride_request[i])
            print(f'New Request list is :{ride_request}')
            i+=1
            return
        i+=1
    print("Rider not found")
def Add_driver():
    driv_id=input("Please enter driver id:")
    new_dname = input("Please enter new driver name:")
    new_vehicle_cap = input("Please enter vehicle capacity:")
    new_current_loc = input("Please enter current location:")
    new_available_routes = input("Please enter available routes:")
    driver_info[driv_id]={'driver _name':new_dname,'vehicle capacity':new_vehicle_cap,'current_location':new_current_loc,'available_routes':new_available_routes}
    print(f"Request has been successfully updated and updated driver info is {driver_info}")
def modify_driver():
    driver_id = input("Enter Driver ID to Modify: ")
    if driver_id in driver_info:
        d = driver_info[driver_id]
        print("Current details:", d)
        d["driver_name"] = input("New Name: ")
        d["vehicle_capacity"] = int(input("New Capacity: "))
        d["current_location"] = input("New Location: ")
        d["available_routes"] = input("New Routes (comma separated): ").split(',')
        print("Driver updated.")
    else:
        print("Driver not found.")
def delete_driver():
    driver_id = input("Enter Driver ID to Delete: ")
    if driver_id in drivers:
        del drivers[driver_id]
        print("Driver deleted.")
    else:
        print("Driver not found.")
def show_reports():
    print("\n---- REPORTS ----")
    print(f"Total Ride Requests: {len(ride_request)}")
    print(f"Total Drivers: {len(driver_info)}")
    print(f"Unique Locations: {unique_loc}")
    print(f"Matched Rides: {len(matched_rides)}")
    print("-----------------\n")
def search_data():
    keyword = input("Enter location or name to search: ").lower()
    print("\n--- Ride Requests ---")
    for r in ride_request:
        if keyword in r["rider_name"].lower():
            print(r)

    print("\n--- Drivers ---")
    for id, d in driver_info.items():
        if keyword in d["driver_name"].lower() or keyword in d["current_location"].lower():
            print(f"{id}: {d}")
def match_routes():
    print("\nAttempting to match rides...")
    for ride in ride_request:
        for d_id, d in driver_info.items():
            if ride["start_location"] in d["available_routes"] and ride["end_location"] in d["available_routes"]:
                if ride["num_passengers"] <= d["vehicle_capacity"]:
                    route_segment = (ride["start_location"], ride["end_location"])
                    matched_rides.append((ride["rider_name"], d["driver_name"], route_segment))
                    print(f"Matched {ride['rider_name']} with driver {d['driver_name']} on route {route_segment}")
                    break
    print("Route matching completed.\n")
if passcheck():
    while True:
        displaymenu()
        choice = input("Enter your choice: ")
        if choice == '1':
            add_ride_request()
        elif choice == '2':
            modify_ride_request()
        elif choice == '3':
            delete_Request()
        elif choice == '4':
            Add_driver()
        elif choice == '5':
            modify_driver()
        elif choice == '6':
            delete_driver()
        elif choice == '8':
            show_reports()
        elif choice == '7':
            search_data()
        elif choice == '9':
            match_routes()
        elif choice == '10':
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice, try again.")



