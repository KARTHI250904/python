'''fp=open("a.txt","r")
linec=0
word=0
character=0
for line in fp:
    words=line.split()
    linec=linec+1
    word=word+len(words)
    character=character+len(line)
print(linec)
print(word)
print(character)'''

fp=open("a.txt","r")
fp1=open("b.txt","w")
fp2=open("c.txt","w")
fp3=open("d.txt","w")
for line in fp:
    words=line.split()
    print(words)
for word in words:
    fp1.append(words[word])
    fp2.append(words[word])
    fp3.append(words[word])