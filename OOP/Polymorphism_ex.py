class Teacher:
    def work(self):
        print("Teaching")

class Doctor:
    def work(self):
        print("Treating patients")

for i in [Teacher(), Doctor()]:
    i.work()