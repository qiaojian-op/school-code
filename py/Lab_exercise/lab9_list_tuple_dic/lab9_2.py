robotics={"Ali","Sara","Ahmed","John","David"}
programming={"Sara","John","David","Mary","Adam"}
print("All members: ")
print(robotics.union(programming))
print("Members of both club: ")
print(robotics.intersection(programming))
print("Robotics club: ")
print(robotics.difference(programming))
print("Programming club: ")
print(programming - robotics)
print("Members of exactly one club: ")
print(robotics.symmetric_difference(programming))
print(f"Totle unique members: {len(robotics.union(programming))}")

robotics.add("Peter")
print(f"Update Robotics club: {robotics}")

programming.remove("Mary")
print(f"Update Programming club:\n {programming}")

team={"Ali","Ahmed"}
print("Is team a subset of Robotics Club?",end="")
print(team.issubset(robotics))