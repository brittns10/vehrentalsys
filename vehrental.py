
#vehicle rental project June 2026

#create GUI

#import modules
from tkinter import *
from tkinter import ttk
import tkinter as tk
import requests
import time
import sqlite3
import random
import datetime

#define connection and cursor

connection = sqlite3.connect("rental_res_sys.db")

cursor = connection.cursor()

#create vehicle table
command_one = """CREATE TABLE IF NOT EXISTS vehicles(vin_number TEXT PRIMARY KEY, space INTEGER, make TEXT, model TEXT, year INTEGER)"""

cursor.execute(command_one)

#create customers table
command_two = """CREATE TABLE IF NOT EXISTS customers(customer_id INTEGER PRIMARY KEY, license_num TEXT, last_name TEXT, first_name TEXT)"""

cursor.execute(command_two)
#create reservation table

command_three = """CREATE TABLE IF NOT EXISTS reservation(reservation_id INTEGER PRIMARY KEY, rent_date TEXT, return_date TEXT, customer_id INTEGER, vehicle TEXT, FOREIGN KEY(customer_id) REFERENCES customers(customer_id), FOREIGN KEY(vehicle) REFERENCES vehicles(vin_number))"""

cursor.execute(command_three)

#add to vehicles

cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('JN1BY1AP0BM326205', 1, 'INFINITI', 'M37', 2011)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('1FT7W2B65FEA20556', 2, 'FORD', 'F-250', 2011)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('4TAVL52N7WZ066869', 3, 'TOYOTA', 'TACOMA', 1998)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('2GTEK13Z161312308',14, 'GMC', 'SIERRA', 2006)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('2GCEK19T741397042', 16, 'CHEVROLET', 'SILVERADO', 2004)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('2G2WP552981132627', 24, 'PONTIAC', 'GRAND PRIX', 2008)")
cursor.execute("INSERT or IGNORE INTO vehicles VALUES ('JNKDA31A03T112791', 25, 'INFINITI', 'I35', 2003)")

#add to customers
cursor.execute("INSERT or IGNORE INTO customers VALUES (234, '8567089', 'SMITH', 'JOE')")
cursor.execute("INSERT or IGNORE INTO customers VALUES (54, 'W-30045678', 'WHITE', 'BILL')")

#add to reservation
cursor.execute("INSERT or IGNORE INTO reservation VALUES ('86789', '2026-06-13', '2029-06-21', 3, '2CTALMECXB6258496')")
cursor.execute("INSERT or IGNORE INTO reservation VALUES ('9034', '2025-04-01', '2028-01-23', 45, '2D4GP44343R365185')")
#commit changes
connection.commit()


#initialize root variable with tk
root = Tk()
root.title("Vehicle Rental System")
root.geometry("900x600")
root.configure(bg="yellow")

#labels
vin_label = ttk.Label(text="Vin Number:")
vin_label.grid(row=3, column=0)
vehicle_ret_lable = ttk.Label(text="Vehicle Info:")
vehicle_ret_lable.grid(row=15, column=0)
stall_num_label = ttk.Label(text="Stalls Occupied:")
stall_num_label.grid(row=18, column=0)
create_res_label = ttk.Label(text="Create a Reservation")
create_res_label.grid(row=25, column=7)
cus_id_label = ttk.Label(text="Customer Id:")
cus_id_label.grid(row=27, column=0)
rent_date_label = ttk.Label(text="Rent Date:")
rent_date_label.grid(row=29, column=0)
return_date_label = ttk.Label(text="Return Date:")
return_date_label.grid(row=31, column=0)
rent_year_lab = ttk.Label(text="Year:")
rent_year_lab.grid(row=29, column=3)
rent_month_lab = ttk.Label(text="Month:")
rent_month_lab.grid(row=29, column=5)
rent_day_lab = ttk.Label(text="Day:")
rent_day_lab.grid(row=29, column=7)

return_year_lab = ttk.Label(text="Year:")
return_year_lab.grid(row=31, column=3)
return_month_lab = ttk.Label(text="Month:")
return_month_lab.grid(row=31, column=5)
return_day_lab = ttk.Label(text="Day:")
return_day_lab.grid(row=31, column=7)

#entry textbox
vin_textbox = ttk.Entry(width=10)
vin_textbox.grid(row=3, column=10)
cus_id = ttk.Entry(width=25)
cus_id.grid(row=27, column=7)
rent_year_entry = ttk.Entry(width=5)
rent_year_entry.grid(row=29, column=4)
rent_month_entry = ttk.Entry(width=5)
rent_month_entry.grid(row=29, column=6)
rent_day_entry = ttk.Entry(width=7)
rent_day_entry.grid(row=29, column=8)


return_year_entry = ttk.Entry(width=5)
return_year_entry.grid(row=31, column=4)
return_month_entry = ttk.Entry(width=5)
return_month_entry.grid(row=31, column=6)
return_day_entry = ttk.Entry(width=7)
return_day_entry.grid(row=31, column=8)





#textspace
vehicle_return = Text(height=2, width=25)
vehicle_return.grid(row=15, column=7)
stall_available = Text(height=2, width=25)
stall_available.grid(row=18, column=7)




#API functions
def pull_vehicle():
    vehicle_return.delete(1.0)
    vin_num = vin_textbox.get()
    api = "https://vpic.nhtsa.dot.gov/api/vehicles/decodevin/" + vin_num + "?format=json&modelyear=2011"
    json_dataa = requests.get(api)
    json_data = json_dataa.json()
    veh_make = json_data["Results"][7]["Value"]
    veh_model = json_data["Results"][9]["Value"]
    veh_model_year = json_data["Results"][10]["Value"]
    veh_type = json_data["Results"][14]["Value"]
    veh_info = f"{veh_model_year} {veh_make} {veh_model}"
    # if veh_model == "None":
    #     veh_info == "ERROR"
    #     if veh_model == "None":
    #         veh_info == "ERROR"
    #         if veh_model_year == "None":
    #             veh_info == "ERROR"
    # else:
    #     veh_info = f"{veh_model_year} {veh_make} {veh_model}"
    vehicle_return.insert(1.0, veh_info)
    #execute does command in SQL
    cursor.execute("SELECT * FROM vehicles WHERE vin_number = ?", (vin_num,))
    #fetch receives from cursor
    veh_in_table = cursor.fetchone()
    #create stall number check function
    def stall_check(): 
        check = True
        while check:
            rand_stall = random.randint(1,80)
            cursor.execute("SELECT space FROM vehicles WHERE space = ?", (rand_stall))
            stall_num = cursor.fetchone()
            if stall_num is None:
                cursor.execute("INSERT into vehicles (vin_number, space, make, model, year) VALUES (?,?,?,?,?)",(vin_num, stall_num, veh_make, veh_model, veh_model_year))
                connection.commit()
                return rand_stall
    #create function for checking vehicles in database
    veh = True
    while veh:
        if veh_in_table:
            print("Vehicle in database")
            veh = False
        else:
            stall_check()
   
#function to check stalls
def check_stalls():
    stall_available.delete(1.0, tk.END)
    cursor.execute("SELECT space FROM vehicles")
    occup_stalls = cursor.fetchall()
    stall_available.insert(1.0, occup_stalls)
    return occup_stalls

#create reservation function
def create_reservation():
    cursor.execute("SELECT vin_number FROM vehicles")
    res_vin = cursor.fetchone()
    res_vin = res_vin[0]
    id_cus = cus_id.get()
    cursor.execute("DELETE FROM vehicles WHERE vin_number =?", (res_vin,))
    day_rent = int(rent_day_entry.get())
    month_rent = int(rent_month_entry.get())
    year_rent = int(rent_year_entry.get())
    day_return = int(return_day_entry.get())
    month_return = int(return_month_entry.get())
    year_return = int(return_year_entry.get())
    if day_rent >= 1 and day_rent <= 31:
        if month_rent >=1 and month_rent <= 12:
            if year_rent >= 2026:
                res_rent_date = f"{year_rent}-{month_rent}-{day_rent}"
    else: 
        error_label = ttk.Label(text="Invalid Input. Please try again.")
        error_label.grid(row=35, column=0)
    if day_return >= 1 and day_return <= 31:
        if month_return >=1 and month_return <= 12:
            if year_return >= 2026:
                res_return_date = f"{year_return}-{month_return}-{day_return}"
    else:
        error_label = ttk.Label(text="Invalid Input. Please try again.")
        error_label.grid(row=35, column=0)
    res_id_num = True
    while res_id_num:
        res_id = int(random.randint(100,5000))
        cursor.execute("SELECT reservation_id FROM reservation WHERE reservation_id = ?", (res_id,))
        res_num = cursor.fetchone()
        if res_num is None:
            res_id_num = False
    res_vin = res_vin[0]
    cursor.execute("INSERT or IGNORE INTO reservation (reservation_id, rent_date, return_date, customer_id, vehicle) VALUES (?,?,?,?,?)", (res_num, res_rent_date, res_return_date, id_cus, res_vin))
    connection.commit()
   
  
#clear function
def clear_all():
    vin_textbox.delete(0, tk.END)
    vehicle_return.delete(1.0, tk.END)
    cus_id.delete(0, tk.END)
    rent_day_entry.delete(0, tk.END)
    rent_month_entry.delete(0, tk.END)
    rent_year_entry.delete(0, tk.END)
    return_day_entry.delete(0, tk.END)
    return_month_entry.delete(0, tk.END)
    return_year_entry.delete(0, tk.END)
    stall_available.delete(1.0, tk.END)
    

    



#buttons
vin_enter_but = ttk.Button(width=5, text="Submit", command=pull_vehicle)
vin_enter_but.grid(row=5, column=10)
check_stall_but = ttk.Button(width=10, text="Check Stalls", command=check_stalls)
check_stall_but.grid(row=20, column=0)
create_res_but = ttk.Button(width=15, text="Create Reservation", command=create_reservation)
create_res_but.grid(row=38, column=10)
clear_but = ttk.Button(width=5, text="Clear", command=clear_all)
clear_but.grid(row=40, column=0)






root.mainloop()


