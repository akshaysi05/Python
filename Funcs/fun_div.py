# Write a function fizzbuzz_summary(n) that takes a positive integer n and returns a dictionary summarizing the FizzBuzz sequence from 1 to n (inclusive):
# "fizz" → count of numbers divisible by 3 only
# "buzz" → count of numbers divisible by 5 only
# "fizzbuzz" → count of numbers divisible by both 3 and 5
# "other" → list of numbers that are none of the above
# result = fizzbuzz_summary(20)

# # Expected output:
# {
#     "fizz": 5,
#     "buzz": 2,
#     "fizzbuzz": 1,
#     "other": [1, 2, 4, 7, 8, 11, 13, 14, 16, 17, 19]
# }


def fizzbuzz_summary(n):
    dsc={"fizz":0,"buzz":0,"fizzbuzz":0,"other":0}
    countf=0
    countb=0
    countfb=0
    others=[]
    
    for lst in n:
        if lst%3==0 and lst%5==0:
            countfb+=1
            dsc["fizzbuzz"]=countfb
        elif lst%3==0:
            countf+=1
            dsc["fizz"]=countf
        elif lst%5==0:
            countb+=1
            dsc["buzz"]=countb
        
        else:
            others.append(lst)
            dsc["other"]=others
    return dsc



n=list(range(1,20))
disc=fizzbuzz_summary(n)
print(disc)