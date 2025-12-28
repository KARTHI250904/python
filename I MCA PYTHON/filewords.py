name=input("Enter file ")
handle=open(name,"r")
text=handle.read()
words=text.split()
print(words)
count=dict()
for word in words:
    count[word]=count.get(word,0)+1
print(count)
bigword=None
bigcount=None
for word,count in count.items():
    if bigcount is None or count>bigcount:
        bigword=word
        bigcount=count
print(bigword,bigcount)