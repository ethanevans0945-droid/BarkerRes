import random
import numpy as np



class Stock:
    def __init__(self, name, rate, var, first):
        self.name=name
        self.rate=rate
        self.tseries=[first]
        self.var=var
        
    def grow(self, factor1, factor2):
        yest = self.tseries[-1]
        fac11 = factor1[0]
        fac12 = factor1[1]
        fac21 = factor1[0]
        fac22 = factor1[1]

        rando = np.random.normal(0,self.var)
        newrate = 1+ self.rate + fac11*fac12 + fac21*fac22 + rando
        yest *= newrate
        self.tseries.append(yest)

        
        
class Trader:
    def __init__(self, size, coeff, strat):
        self.size = size
        self.coeff = coeff
        self.strat= strat
        
    def makecoeff(self, data):
        if self.strat=='DCA':
            # modify the dca so that it only returns the weights of its portfolio on any day
            demand= dca(data)
            return self.size * demand
        
            
        if self.strat=='VI':
            # modify the vi so that it only returns the weights of its portfolio on any day
            demand= vi(data)
            return self.size * demand

        
        

class Model:
    def __init__(self, players, stocks):
        self.A= Stock('A', np.log(0.05)/252, 0.025, 100)
        self.B= Stock('B', np.log(0.07)/252, 0.04, 100)
        self.VI= Trader(0.5, 1, 'VI')
        self.DCA= Trader(0.5, 1, 'DCA')
        
        
        
        
    # def day(self, ):
    