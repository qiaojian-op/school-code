temperatures=(30,32,29,34,31,28,33)
days=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")

for i in range(7):
    print(f"{days[i]}: {temperatures[i]}")
print("")

print(f"Highest tempreture: {max(temperatures)}")
print(f"Lowest temprture: {min(temperatures)}")
print(f"Average tempreture: {sum(temperatures)/7:.1f}")
print(f"The hottest day: {days[temperatures.index(max(temperatures))]}")
print("")

x=int(input("Enter a tempreture to search: "))
if x in temperatures:
    print("Tempreturn exists in the tuple.")
tem_add=(32,30,35)
temperatures=temperatures+tem_add

print(f"Combined tempretures: {temperatures}")