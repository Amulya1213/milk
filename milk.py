Name = input("enter farmer name:")
litre = int(input("enter milk supplied in litres:") )
rate = int(input("enter rate per litre:"))

delivery = int(input("enter delivery charge:"))

payment = litre * rate + delivery                    

print("Total payment:",payment)
print("farmer name:",Name)