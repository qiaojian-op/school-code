students = {
 "S1": 85,
 "S2": 72,
 "S3": 90,
 "S4": 65,
 "S5": 78,
 "S6": 92,
 "S7": 55,
 "S8": 88,
 "S9": 60,
 "S10": 95
}

for k,v in students.items():
    if v>=85:
        print(f"{k}: {v}")