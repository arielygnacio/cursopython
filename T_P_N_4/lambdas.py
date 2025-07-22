#def es_par(numero):
    #return numero % 2 == 0
        #return True
    #else:
        #return False
        
es_par = lambda numero: numero % 2 == 0
print(es_par(86)) 
print((lambda numero: numero % 2 == 0)(86))