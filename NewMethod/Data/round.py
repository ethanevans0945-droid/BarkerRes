import numpy as np
import matplotlib.pyplot as plt


def showearth(length):
    radi = 3963
    theta = length / radi
    thetas = np.linspace(-theta, theta, 10000)
    x = np.cos(thetas + (np.pi / 2))
    samples = np.random.normal(loc=0, scale=0.0001, size=len(thetas))
    y = np.sin(thetas + (np.pi / 2))
    plt.ylim(0.9, 1.1)
   
    plt.plot(x, y)
    plt.show()


def showline(length):
    radi = 3963
    theta = length / radi
    thetas = np.linspace(-theta, theta, 10000)
    
    x = np.cos(thetas+(np.pi/2))
    y = np.ones_like(x)
    # samples = np.random.normal(loc=0, scale=0.0001, size=len(thetas))
    plt.ylim(0.9, 1.1)

    plt.plot(x, y)

    plt.show()
    

    
def test(length):
    for i in range(10):
        value = np.random.choice([True, False])
        if value:
            showearth(length)
            print('Earth')
        else:
            showline(length)
            print('line')


test(80)