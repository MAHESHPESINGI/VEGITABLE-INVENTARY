 
#vegitables
user = 'mahi'
password = '123'

print('*'*10,' Vegitables cart','*'*10)
vegitables = ['Bringel','carrot','Cabbage','Tomato']
quantity = [10,11,12,13]
price = [10,15,20,10]
custmer = []
custmer1 = []
ph = []
ph1 = []
celling_price = []
veg_cart = []
quant_cart = []
prc_cart=[]
re_profit = []

while True:
    print('1.shopkeeper')
    print('2.customer')
    ch = int(input('choose a number:'))
    if ch == 1 :
        while True:
            login = input('enter user name:')
            pas = (input('enter password:'))
            if (login == user) and (pas == password):
                print('login succesfully')
                print()
                while True:
                    print('1.adding items')
                    print('2.remove items')
                    print('3.updating items')
                    print('4.view')
                    print('5.view customer details')
                    print('6.total revenue profit')
                    print('7.exit')
                    print()
                    choos = int(input('choos a number:'))
                    if choos == 1:
                        while True:
                            print('you are choosing adding')
                            item = input('which item you want to added:')
                             
                            if item in vegitables:
                                 print(item,'is already existed')
                                    
                                    
                            else:
                                                                
                                qty = float(input('hoe many kgs you want to added:'))
                                amount = int(input('which price you want to added:'))
                       
                                vegitables.append(item)
                                quantity.append(qty)
                                price.append(amount)
                                    
                                print(item,'is added succesfully')
                                print()
                                n=input('if you want to clos it say (yes/no):')
                                if n == 'yes':
                                    print('exit')
                                    break
                                print()
                    elif choos == 2:

                        while True:
                            print('you are choosing remove')
                            print('1.rem_item')
                            print('2.rem_qty')
                            print('3.exit')
                            choose = int(input('choose one option:'))
                            if choose == 1:
                                while True:
                                    print('you choose remove item')
                                    rem_item = input('which item you want to remove:')
                                    if rem_item in vegitables:
                                        Idx = vegitables.index(rem_item)
                                        qt = quantity[Idx]
                                        amt = price[Idx]
                                        vegitables.remove(rem_item)
                                        quantity.remove(qt)
                                        price.remove(amt)
                                        print(rem_item,'is removed')
                                        print()
                                    else:
                                        print(rem_item,'is not existed')
                                        print()
                                    ch=input('you wnat to remove another item say (yes/no):')
                                    if ch == 'no':
                                        print('exit')
                                        break
                                    print()
                            elif choose == 2:
                                while True:
                                    print('you choose remove quantity')
                                    rem_item = input('which item:')
                                    
                                    if rem_item in vegitables:
                                        rem_qty = float(input('How many kgs you want to remove:'))
                                        Idx = vegitables.index(rem_item)
                                        qty = (quantity[Idx])-rem_qty
                                        quantity[Idx] = qty
                                        
                                    else:
                                        print(rem_item,'is not existed')
                                    ch = input('you want to remove again say (yes/no):')
                                    if ch == 'no':
                                        print('exit')
                                        break
                            elif choose == 3:
                                print('exit')
                                break
                            else:
                                print('choose correct one')
                    elif choos == 3:
                        while True:
                            print('you are choosing updating')
                            print('1.updating_quantity')
                            print('2.updating_price')
                            print('3.exit')
                            ch = int(input('choose a number:'))
                            if ch == 1:
                                while True:
                                    print('you choose update the quantity')
                                    item = input('enter the item name:')
                                    if item in vegitables:
                                        up_qty = float(input('which quantity you want to update:'))
                                        Idx = vegitables.index(item)
                                        qty = (quantity[Idx])+up_qty
                                        quantity[Idx] = qty
                                    else:
                                        print(item,'is not existed')
                                        print()
                                    ch = input('you want to updat again say (yes/no):')
                                    if ch == 'no':
                                        print('exit')
                                        break
                                    print()
                            elif ch == 2:
                                while True:
                                    print('you choose update the price')
                                    item = input('enter the item name:')
                                    if item in vegitables:
                                        up_prc = int(input('which price you want to update:'))
                                        Idx = vegitables.index(item)
                                        prc = (price[Idx])+up_prc
                                        price[Idx] = prc
                                    else:
                                        print(item,'is not existed')
                                        print()
                                    ch = input('you want to price update again say (yes/no):')
                                    if ch == 'no':
                                        print('exit')
                                        break
                                    print()
                            elif ch == 3:
                                print('exit')
                                break
                            else:
                                print('choose correct one')
                                print()
                    elif choos == 4:
                        print(f"{'vegitables':<10} {'quantity':<10} {'price':<10}" )
                        for a,b,c in zip(vegitables,quantity,price):
                            print(f"{a:<10} {b:<2}{'kgs':<10} {c:<10}" )
                            print()
                    elif choos == 5:
                        print(f"{'name':<20} {'phone':<23} {'Bill':<20}")
                        print()
                        for x,y,z in zip(custmer1,ph1,celling_price):
                            print(x,' '*10,y,' '*10,z)
                            print()
                    elif choos == 6:
                        while True:
                            print('1.profit')
                            print('2.remaining profit') 
                            print('3.exit')
                            ch = int(input('choose a number:'))
                            if ch == 1:
                                print('*'*10,'your profit','*'*10)
                                print()
                                print()
                                profit = sum(celling_price)
                                print('you are profit-',profit)
                                print()
                                print('*'*10,'your profit','*'*10)
                            elif ch == 2:
                                print('remaining profit')
                                print()
                                mult = [n*m for n,m in zip(quantity,price)]
                                re_profit = mult
                                print(f"{'vegitables':<10} {'amount':<10}")
                                for a,b,c in zip(vegitables,quantity,re_profit):
                                    print(f"{a:<15}{b:<10}{c}")
                                print('*'*10,'Revenue profit','*'*10)
                                total_amount = sum(re_profit)
                                total1 = total_amount+profit
                                print('total amount ',' '*10,total1)
                                print()
                                print('you are profit',' '*9,profit)
                                print()
                                print('revenue profit ',' '*8,total1-profit)
                                print()
                                print('*'*10,'Revenue profit','*'*10)
                            elif ch == 3:
                                print('exit')
                                break
                            else:
                                print('choose correct one')
                                                   
                    elif choos == 7:
                            print('exit')
                            break

                else:
                    print('enter correct details')
                    print()
            ch = input('if yuo wnat repet again say (yes/no):')
            if ch == 'no':
                print('exit')
                break
                    
    elif ch == 2:
        while True:
            print('1.add cart')
            print('2.remove cart')
            print('3.modify cart')
            print('4.view cart')
            print('5.Bill')
            print('6.exit')
            print()
            ch = int(input('choose one:'))
            if ch == 1:
                print('you choose adding cart')
                while True:
                    item = input('which item you want :')
                    if item in vegitables:
                        Idx = vegitables.index(item)
                        qty = float(input('how many kgs you want:'))
                        if qty <= quantity[Idx]:
                            Idy = quantity[Idx]-qty
                            quantity[Idx] = Idy
                            veg_cart.append(item)
                            quant_cart.append(qty)
                            amount = qty*price[Idx]
                            prc_cart.append(amount)
                            print('adding sucessfully')
                        else:
                            print('out of stock')
                    else:
                        print('out of stock')
                    ch = input('if you want add again say (yes/no):')
                    if ch == 'no':
                        print('exit')
                        print()
                        break
            elif ch == 2 :
                while True:
                    print('you choose remove cart')
                    item = input('which item you want to remove:')
                    if item in veg_cart and vegitables:
                        f = vegitables.index(item)
                        g = quantity[f]
                        Idx = veg_cart.index(item)
                        qt1 = quant_cart[Idx]
                        amt = prc_cart[Idx]
                        veg_cart.remove(item)
                        quant_cart.remove(qt1)
                        prc_cart.remove(amt)
                        h = g + qt1-qt
                        quantity[f] = h
                        print(item,'is removed:')
                        print()
                    else:
                        print(item,'is not existed')
                        print()
                    ch=input('you wnat to remove another item say (yes/no):')
                    if ch == 'no':
                        print('exit')
                        break
                    print()
            elif ch == 3 :
                print('you choose modify the cart')
                while True:
                    print('1.modify cart')
                    print('2.exit')
                    ch = int(input('choose one option:'))
                    if ch == 1 :
                        print('you choose modify cart')
                        while True:
                            item = input('enter the item name:')
                            if item in veg_cart and vegitables:
                                Idz = vegitables.index(item)
                                print('you want to add using (+sign) or remove using (-sign)')
                                qt = float(input('which quantity you want to update:'))
                                Idx = veg_cart.index(item)
                                if qt <= Idy:
                                    qty = (quant_cart[Idx])+qt
                                    quant_cart[Idx] = qty
                                    qtz = prc_cart[Idx]+(qt*price[Idz])
                                    prc_cart[Idx] = qtz
                                    print('modify succesfully')
                                    print()
                                else:
                                    print('out of stock',Idy)
                    
                            else:
                                print(item,'is not existed')
                                print()
                            ch = input('you want to updat again say (yes/no):')
                            if ch == 'no':
                                print('exit')
                                break
                            print()
                    elif ch == 2 :
                        print('exit')
                        break
                    else:
                        print('choose correct one')
                        print()
            elif ch == 4 :
                    print('you are choosing view cart')
                    total = sum(prc_cart)
                    for x,y,z in zip(veg_cart,quant_cart,prc_cart):
                        print()
                        print(f"{x:<10}{y:<2}{'Kgs':<10}{z:<10}")
                        print()
                    print('*'*10,'you are amount','*'*10)
                    print()  
                    print('total amount        =',total)
                    print()
                    print('*'*10,'you are amount','*'*10)
            elif ch == 5:
                while True:
                    print('enter FIRST letter capital and SECOND starting small leters ')
                    name = input('enter custermer name:')
                    if name.istitle():
                        print('enter ten digits number')
                        custmer.append(name)
                        phone = input('enter valibule number:')
                        x = len(phone)
                        if phone.isdigit() and x == 10 and phone >= str(6000000000) and phone <= str(9999999999) :
                            ph.append(phone)
                            print('thank you for the choosing this shop (sir/mam)')
                            print()
                            print('*'*10,'BILL','*'*10)
                            print()
                            print('custmer name      =',custmer)
                            print()
                            print('custmer phone     =',ph)
                            print()
                            print('total amount      =',total)
                            print()
                            print('*'*10,'BILL','*'*10)
                            celling_price.append(total)
                            custmer1.append(custmer)
                            ph1.append(ph)
                            custmer = []
                            ph = []
                            prc_cart = []
                            break
                        else:
                            print('enetr ten digits number plz')
                            print()
                    else:
                        print('enter FIRST letter capital and SECOND starting small leters ')
                        print()
                                
            elif ch == 6:
                    print('exit')
                    break
            else:
                print('choose correct one')
                print()
        
    else :
        print('choose correct number')
        print()
    ch = input('if you want exit to home (yes/no):')
    if ch == 'yes':
        print('exit')
        break
        print()
    




















































            




                
        
