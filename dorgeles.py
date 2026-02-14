#Tuğrulhan Dönmez
import random
from main import *
diziler=[['ahmet','mehmet','mahmut'],
        ['nhaga','aspirilla','singo','boey' ],
        ['icardi','osimhen','onuachu','benzema','henry','zidane' ],
        ['mertens', 'apokerim','sanchez','lang','muslera']
]

for i in diziler:
     abc=selahaddin(i)
     print(abc)


while True:
    r=random.randint(1,100)
    print('Value of stock: ',r)
    rsi(r)