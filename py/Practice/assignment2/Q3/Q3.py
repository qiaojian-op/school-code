import sys
import os

def main():
    if len(sys.argv) < 2:
        print("Error!")
        sys.exit(1)
    branch_name = sys.argv[1]
    sender=input("Please enter your name: ")
    receiver=input("Please enter receiver's name: ")
    weight=float(input("Please enter the weight of the shipment (kg): "))
    zone=input("Please enter Delivery Zone (Local/Express): ")
    if weight<=0:
        print("Invalid weight!")
        sys.exit(1)
    if zone=="Local":
        fee=5.0+2.0*weight
    elif zone=="Express":
        fee=10.0+4.5*weight
    else:
        print("Invalid Delivery Zone!")
        sys.exit(1)
    record=f"Sender: {sender}, Weight: {weight} kg, Receiver: {receiver}, Zone: {zone}, Fee: RM{fee:.2f}\n"
    filename = os.path.join(os.path.dirname(__file__), "shipments.txt")
    with open(filename, "a") as file:
        file.write(record)

    with open(filename, "r") as file:
        print("Shipment Records:")
        print(f"Branch: {branch_name}")
        print(file.read())
main()