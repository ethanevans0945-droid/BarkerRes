import matplotlib.pyplot as plt
import numpy as np

# adjustments for Dollar Cost averaging
rang=0
amount=100
freq= 40
start=0
companies = ['aapl','adm']


def dca(amount, freq, start, companies):

    # moneys spent on a stock on any given day
    compper = []
    # market capitalization of a stock on any given day
    compmc = []
    # prices of a company
    comppri = []
    # quantity of a company
    compq = []
    # total holdings
    hold = []

    # adds a space for the quantity of each compamt
    for i in range(len(companies)):
        comp=len(companies)
        companies[i]= companies[i].upper()
        compper.append([])
        compmc.append([])
        comppri.append([])
        compq.append([])
        hold.append([])
    
    #creates the x values
    x=[]

    with open(rf"C:\Users\ethan\OneDrive\Desktop\Work\Stockdata\data_for_{companies[i]}.csv", 'r') as file:
        lines=file.readlines()
        lines=lines[2:]
        for i in lines:
            x.append(lines.index(i))
            
            
# C:\Users\ethan\OneDrive\Desktop\Work\Stockdata\data_for_AAPL.csv
    for i in range(len(companies)):
        with open(rf"C:\Users\ethan\OneDrive\Desktop\Work\Stockdata\data_for_{companies[i]}.csv", 'r') as file:
            lines=file.readlines()
            lines=lines[2:]
            for j in lines:
                j = j.split(",")
                compmc[i].append(round(float(j[-1][:-2])))
                comppri[i].append(round(float(j[-2]),6))


    # this will determine when the it will start
    x=x[start:]
    for i in range(comp):
        comppri[i]= comppri[i][start:]

    
    
    # gets percentage of how much of the investment should be spend on each stock daily
    for i in range(len(x)):
        dayprices = [compmc[j][i] for j in range(len(companies))]
        mccap = sum(dayprices)
        for j in range(len(companies)):
            quantity = round(compmc[j][i] / mccap, 4)
            compper[j].append(quantity*amount)

    # gives indexes of dates that will be invested
    dates = np.arange(0, len(x), freq)

    for j in range(len(companies)):
                quantity = compper[j][0]/comppri[j][0]
                compq[j].append(round(quantity,3))

    for i in range(1,len(x)):
        if i in dates:
            for j in range(len(companies)):
                quantity = compper[j][i]/comppri[j][i]
                compq[j].append(round(compq[j][-1]+quantity,3))
        else:
            for j in range(len(companies)):
                compq[j].append(compq[j][-1])

    for i in range(len(x)):
        for j in range(len(companies)):
            hold[j].append(round(comppri[j][i]*compq[j][i],3))

    money=[amount]
    for i in range(1,len(x)):
        if i in dates:  
            money.append((money[-1]+amount))
        else:
            money.append((money[-1]))

    totaldca= sum([i[-1] for i in hold])

    
    
    return hold, money, x, compmc


dca(amount, freq, start, companies)