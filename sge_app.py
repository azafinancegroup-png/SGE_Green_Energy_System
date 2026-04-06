import os

def calculate_solar(units):
    panels = round(float(units) / 50) 
    savings = float(units) * 0.25 
    return panels, savings

print("==================================")
print("   SGE: SPANISH GREEN ENERGY      ")
print("      ENERGY AUDIT SYSTEM         ")
print("==================================")

naam = input("Client ka Naam: ")
phone = input("Phone Number: ")
units = input("Monthly Electricity Units (kWh): ")

panels, bachat = calculate_solar(units)

print(f"\n--- SGE RECOMMENDATION ---")
print(f"Zaroori Panels: {panels}")
print(f"Mahana Bachat (Estimated): €{bachat}")

with open("sge_clients_data.txt", "a") as file:
    file.write(f"Naam: {naam} | Phone: {phone} | Units: {units} | Panels: {panels} | Savings: €{bachat}\n")

print(f"\n[SUCCESS] {naam} ka Energy Audit save ho gaya!")
