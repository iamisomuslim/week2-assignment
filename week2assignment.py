#variant 3
room1_ty=input("Room 1 description: ")
room1_rate=float(input("Room 1 rate: "))
room2_ty=input("Room 2 description: ")
room2_rate=float(input("Room 2 rate: "))
room3_ty=input("Room 3 description: ")
room3_rate=float(input("Room 3 rate: "))
membership=input("Are you a hotel member? (yes/no):")
print("-----Invoice-----")
print(f"{room1_ty}  ${room1_rate}")
print(f"{room2_ty}  ${room2_rate}")
print(f"{room3_ty}  ${room3_rate}")
print("-"*17)
subs=room1_rate+room2_rate+room3_rate
print(f"Subtotal {subs}")
discount=subs*0.12
is_member0=(membership=="yes" and subs>300) and print(f"Member discount(12%) -${discount}")
is_member1=(membership=="yes" and subs<=300) and print(f"Member discount(12%) $0.00")
isnot_member2=(membership=="no") and print("Member discount(12%) $0.00")
subs2=subs-discount
after_discount0=(membership=="yes" and subs>300) and print(f"After dicount ${subs2}")
after_discount1=(membership=="yes" and subs<=300) and print(f"After dicount ${subs}")
after_discount2=(membership=="no") and print(f"After discount ${subs}")
charge_notapplies=(membership=="yes") and print("Service charge (10%): 0.00$")
subs3=subs*0.1
charge_applies=(membership=="no") and print(f"Service charge (10%): {subs3}$")
print("-"*17)
subs4=subs2
subs5=subs
subs6=subs+subs3
total_yes1=(membership=="yes" and subs>300) and print(f"Total: {subs4}")
total_yes2=(membership=="yes" and subs<=300) and print(f"Total: {subs5}")
total_no=(membership=="no") and print(f"Total: {subs6}")
print("-"*17)
is_discount_applied=(membership=="yes" and subs>300)
is_charge_applied=(membership=="no")
print(f"Discount applied : {is_discount_applied}")
print(f"Charge applied   : {is_charge_applied}")
print("-"*17)
