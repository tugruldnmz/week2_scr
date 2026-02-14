A=[['a','b','c','d']
, ['g','h','m'],
   ['s','t','m']
]
B=['yahya','hamza','ali','musa']

def selahaddin(Arr):
   count = 0
   try:
       while True:
         x=Arr[count]
      #print(count)
         count+=1

   except:
      pass
   return count
a=selahaddin(B)
#print(type(a))
print(a)



def rsi(value):
    if value<20:
        print('Buy Stock----------')

    elif value>80:
        print('---------Sell stock')

    else:
        print("Hold on!")



#print(lenFunc(A))
 #for i in  A:
  # for j in i:
   # print(j)
#print(len(A))