import sys
import os

def main():

    if len(sys.argv) < 2:
        print("Error!")
        print("Usage: python gym.py <Gym_name>")
        sys.exit(1)

    gym_name = sys.argv[1]

    print(f"--- Welcome to {gym_name} Member Registration System! ---")

    member_name = input("Please enter your name: ")
    membership_plan = input("Please select a membership plan (Monthly/Annual): ")
    fee = int(input("Please enter monthly fee(RM): "))

    filename = os.path.join(os.path.dirname(__file__), "members.txt")

    with open(filename, "a") as file:
        file.write(f"Name: {member_name}, Plan: {membership_plan}, Fee: {fee} RM\n")
        print("Member registered successfully!")
    with open(filename, "r") as file:
        print(f"Gym: {gym_name}")
        print(file.read())

main()
