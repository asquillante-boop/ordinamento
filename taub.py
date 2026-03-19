import json

def ordine_di_priorita():
 with open('clienti.json', 'r') as f:
     data = json.load(f)
    

     list(f)

  



 

 r = sorted(data, key=lambda x: x["priorita"], reverse=True)
 print(r)























































