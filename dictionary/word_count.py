# words=["hai","hello","hai","hello","welcome","congrats","welcome"]

# write a program to display word frequency
text="this is a python program , this python program is a life saver"
words=text.split(" ")
word_count={}

for i in words:
    if i in word_count:
        word_count[i]+=1

    else:
        word_count[i]=1

# print(word_count)    

for k,v in word_count.items():
    if v>1:
        print(k)



        """
        def keys(self)
        def values(self)
        def items(self)
        def get(self,key)
        def pop(self,key)
        def updates(self)
        """


        """  
        text = "ababc"

        write a program to display 1st recursive character
        
        """