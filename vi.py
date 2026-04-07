import numpy as np
import matplotlib.pyplot as plt

def vi( amount, freq, start, companies):
    comp= len(companies)
    comppri = [] #eventually gets turned into log
    real=[] #real prices
    graph=[]
    quantities=[]
    hold=[]

    for i in range(comp):
            companies[i]= companies[i].upper()
            comppri.append([])
            quantities.append([0])
            hold.append([])
            graph.append([])
    
# gets all of the prices for the companies
    for i in range(len(companies)):
        with open(rf"C:\Users\ethan\OneDrive\Desktop\Work\Stockdata\data_for_{companies[i]}.csv", 'r') as file:
            lines=file.readlines()
            lines=lines[2:]
            for j in lines:
                j = j.split(",")
                comppri[i].append(round(float(j[-2][:-2])))
            

    
    
    x= [i-start for i in range(len(comppri[0]))]
    x=x[start:]
    for i in range(comp):
        comppri[i]= comppri[i][start:]

    lenx=len(x)//freq
    dates=[i*freq for i in range(1,lenx)]

   

    def exp_func(x, a, b):
        return a * np.exp(b * x)


    for i in range(len(x)):
        if i in dates:
            diff = []
            for j in range(comp):
                prices1= comppri[j][:i-1]
                prices=np.array(prices1) + 1e-8
                logpri= np.log(prices)
                b, a_ln = np.polyfit(x[:i-1], logpri, 1)
                a = np.exp(a_ln)
                pred = a * np.exp(b * i)
            # if you only want to incorporate short term in the regression
        #    popt, pcov = curve_fit(exp_func, x, comppri[j][x-rang:x])
                dif= prices[-1]- pred
                dif= np.exp(dif)
                diff.append(dif)
                new=[a * np.exp(b * d) for d in range(i-freq, i)]
                graph[j]+=new
           
            
            den= sum(diff)
            for j in range(comp):
                if len(quantities[j])!=0:
                # quantities[j].append(amount*(diff[j]/den)+(quantities[j][-1]))
                    quantities[j].append((amount*(diff[j]/den)/comppri[j][i])+quantities[j][-1])

                else:
                    quantities[j].append(amount*(diff[j]/den)/comppri[j][i])
                
        
        else:
            for j in range(comp):
                quantities[j].append(quantities[j][-1])



    stop=len(graph[0])
    


    for j in range(comp):
        for i in range(len(x)):
            hold[j].append(quantities[j][i] * comppri[j][i])
        
    finalmoney= sum([i[stop]  for i in hold])
    
    return finalmoney, hold, comppri, graph, stop
        
