class dog:


    species="dog"


    def __init__(self,name,age):
        self.name=name
        self.age=age
    
poodle=dog("poodle",10)
labrador=dog("labrador",15)

print("poodle is {}".format(poodle.species))
print("labrador is also {}".format(labrador.species))


print("{} is a {}".format(poodle.name,poodle.age))
print("{} is a {}".format(labrador.name,labrador.age))