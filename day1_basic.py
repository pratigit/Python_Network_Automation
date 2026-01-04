# Tuple : collection of items 
# immutable 
ip_add = ("10.1.1.1","10.1.1.2")
print (type(ip_add))
# set : {}
vlan = {10,20,30,40}
print(type(vlan))
# adding element
vlan.add(50)
print (vlan)
# Remove vlan 
vlan.remove(50)
print (vlan)
# Set Operation
# Union operation : combine 
vlan1 = {10,2,50,60}
vlan2 = {20,25,200,300}
union = vlan1 | vlan2
print (union)
# Intersection : &
intersection = vlan1 & vlan2
print(intersection)
# Sysmmetric diff oprtation
result = vlan1 ^ vlan2
print (result)
