from dca import dca
from vi import vi
import matplotlib.pyplot as plt 
from itertools import combinations

companies = ['f', 'cost', 'irwd', 'shel']
amount = 100
freq = 100
start = 0


def showcombined(amount, freq, start, companies):
    lenc= len(companies)
    for i in range(lenc):
        companies[i]= companies[i].upper()
    
    holddca, money, x, compmc = dca(amount, freq, start, companies) 
    finalmoney, hold, comppri, graph, stop = vi(amount, freq, start, companies) 

    totaldca = sum([i[stop] for i in holddca])

    fig, axes = plt.subplots(2, 2, figsize=(15, 8))
    colors=['r','b','m','k','y','m']

    # plots dca
    a1= axes[0, 0]
    for j in range(len(companies)):
        a1.plot(x[:stop], compmc[j][:stop], f'{colors[j]}', label=f'{companies[j]}')
    a1.legend()
    a1.set_title("Market Capitalization")


    a2= axes[0, 1]
    a2.plot(x[:stop], money[:stop], color='g', label='Total Invested')
    for j in range(len(companies)):
        a2.plot(x[:stop], holddca[j][:stop],f'{colors[j]}', label=f'{companies[j]}')
    a2.legend()
    a2.set_title(f"Dollar cost averaging, ${totaldca:,.2f}")
    
    
    
    
    
    a3=axes[1,0]
    a4=axes[1,1]
    a4.plot(x[:stop], money[:stop], color='g', label='Total Invested')

    for j in range(lenc):
        a3.plot(x[:stop], graph[j][:stop], color=f'{colors[j]}', linestyle='--', linewidth=1)
        a3.plot(x[:stop], comppri[j][:stop], label=f"{companies[j]}", color=colors[j])
        a4.plot(x[:stop], hold[j][:stop],label=f"{companies[j]}", color=colors[j])


    a3.legend()
    a3.set_title('Stock Prices and their Approximations')
    a4.legend()
    a4.set_title(f'Value Investing= ${finalmoney:,.2f}')
    
    plt.show()

    

    
showcombined(amount, freq, start, companies)

def power_set(lst):
    ps = []
    for r in range(len(lst) + 1):
        for combo in combinations(lst, r):
            ps.append(list(combo))
    return ps[len(lst)+1:]

def winner(amount, freq, start, companiesall):

    for companies in companiesall:
        count=0
        lenc= len(companies)
        for i in range(lenc):
            companies[i]= companies[i].upper()
            holddca, _, _ , _ = dca(amount, freq, start, companies) 
            finalmoney, _, _, _, stop = vi(amount, freq, start, companies) 

            totaldca = sum([i[stop] for i in holddca])
            
            if totaldca>finalmoney:
                count+=1
                
    
    return count/len(companiesall)


# print(winner(amount, freq, start,power_set(companies)))





