import string
sentence=input("Enter a sentence: ")
def unique(sentence):
    words=sentence.lower()
    for i in string.punctuation:
        words=words.replace(i,"")
    words=words.split()
    s=set(words)
    return sorted(s)

if sentence=="":
    print("Empty sentence")
else:
    print("Unique words:")
    for i in unique(sentence):
        print(i)
