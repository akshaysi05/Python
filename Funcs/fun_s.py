# Write a function word_frequency(sentence) that takes a string and returns a dictionary where each key is a word and the value is how many times it appears. The function should:
# Be case-insensitive ("Hello" and "hello" count as the same word)
# Ignore punctuation (. , ! ?)
# Sort the result by frequency in descending order

# sentence = "Hello world! hello Python. World is great, Python is fun."

# result = word_frequency(sentence)

# # Expected output:
# {
#     "hello": 2,
#     "world": 2,
#     "python": 2,
#     "is": 2,
#     "great": 1,
#     "fun": 1
# }


def word_frequency(s_lst):
    # dsc={"hello": 0,"world": 0,"python": 0,"is": 0,"great": 0,"fun": 0}
    low_sen=sentence.lower().replace("!", "").replace(".", "").replace(",", "")
    s_sen=low_sen.split(" ")
    s_lst=list(s_sen)
    freq={}
    # counth=0
    # countw=0
    # countp=0
    # counti=0
    # countg=0
    # countfn=0
    # for sen in s_lst:
    #     if sen=="hello":
    #         counth+=1
    #         dsc["hello"]=counth
    #     if sen=="world":
    #         countw+=1
    #         dsc["world"]=countw
    #     if sen=="python":
    #         countp+=1
    #         dsc["python"]=countp
    #     if sen=="is":
    #         counti+=1
    #         dsc["is"]=counti
    #     if sen=="great":
    #         countg+=1
    #         dsc["great"]=countg
    #     if sen=="fun":
    #         countfn+=1
    #         dsc["fun"]=countfn
    for sen in s_lst:
        if sen in freq:
            freq[sen] +=1
        else:
            freq[sen]=1


    return freq


sentence = "Hello world! hello Python. World is great, Python is fun."

disc=word_frequency(sentence)
print(disc)
# print(s_lst)