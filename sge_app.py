import os

print("==================================")
print("   SGE: SPANISH GREEN ENERGY      ")
print("==================================")

# Client ka data lene ke liye
naam = input("Client ka Naam: ")
phone = input("Phone Number: ")
bijli_units = input("Monthly Units (Wapda): ")

# Data ko save karna (Ye file khud hi ban jayegi)
with open("sge_clients_data.txt", "a") as file:
    file.write(f"Naam: {naam} | Phone: {phone} | Units: {bijli_units}\n")

print(f"\n[SUCCESS] {naam} ka record SGE system mein save ho gaya!")
