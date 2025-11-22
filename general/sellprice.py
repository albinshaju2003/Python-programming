s_price=int(input("Enter the purchase price: "))
m_rate=int(input("Enter the margin rate"))

profit=m_rate/100*s_price
sell_price=s_price+profit
print("The selling price is:",sell_price)