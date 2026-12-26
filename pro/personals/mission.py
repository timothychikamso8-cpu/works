class Mission:


    def __init__(self,name,urgency):
        self.name = name
        self.urgency = urgency
        self.done =  False

    def complete_work(self):
        self.done = True


    def __str__(self):
        if self.done:
            return f"[completed] {self.name} {self.urgency}"
        else:
            return f"[pending] {self.name} {self.urgency}"

mission = []

def add ():
    try:
        while True:
            name = input("input mission nmae here: ")
            urgency = int(input("input urgency levels here"))
            if urgency > 5:
                print("urgency level not needed")
            else:
                mission.append(d)
                break

            print('mission not created')

    except ValueError as e:
        print("pls input an urgency number",e)
            


        
d = Mission("task","urgency : 2" )

print(d)
d.add_mission()
for m in mission:
    print(m)
d.complete_work()
print(d)