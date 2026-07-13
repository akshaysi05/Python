# 21. enumerate()

# enumerate(iterable, start=0)
 
# fruits=["Aplle","Mango","Orange"]
# fru=enumerate(fruits)
# for inde,i in fru:
#     print(inde,i) 



fruits=["Aplle","Mango","Orange"]
fru=enumerate(fruits, start=1)

print(dict(fru))

