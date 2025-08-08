class cat:
    species = "animal"
    def __init__(self, name, age):
        self.name = name
        self.age = age
roony = cat("ROONY", 10)
woony = cat("WOONY", 15)
print("roony is a {}".format(roony.__class__.species))
print("woony is also a {}".format(woony.__class__.species))
       
print("{} is {} years old".format(roony.name, roony.age))
print("{} is {} years old".format(woony.name, woony.age))