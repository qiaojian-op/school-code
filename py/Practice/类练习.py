class car():
    def __init__(self,brand,start_speed=0):
        self.brand=brand
        if start_speed<0:
            start_speed=0
        self.current_speed_speed=start_speed

    def display(self):
        print(f"Brand: {self.current_speed} Speed: {self.current_speed}")

    def accelerating(self,amount):
        self.current_speed+=amount
        self.display()

    def braking(self,amount):
        self.current_speed-=amount
        if self.current_speed<0:
            self.current_speed=0
        self.display()

def main():
    Car1=car("BYD",22)
    Car2=car("Proton",77)

    Car1.accelerating(44)

    Car2.braking(11)

main()

    
