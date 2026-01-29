import numpy as np
from scipy import linalg
import matplotlib.pyplot as plt

def genResponse(genNum,startValue,endValue):
    
    # Simulation parameters
    Ts = 0.001;
    nStep = 15;
    time = nStep*Ts;
    t = np.arange(0, time, Ts);
    
    # system model
    a1 = [0,0,0,0,0,0,0,0];
    a2 = [0,0,0,0,0,0,0,0];
    a3 = [0,0,0,0.6,0,0,0,0];
    a4 = [1,1,0.4,0,0,0,0,0];
    a5 = [0.6,0,0,0,0,0,0,0];
    a6 = [0.7,0,0,0,1,0,0,0];
    a7 = [0,0,0,0,0,0.8,0,0];
    a8 = [0,0,0,0.3,0,0,0,0];
    A = np.array([a1,a2,a3,a4,a5,a6,a7,a8]);
    
    # perturbation gen
    B = np.zeros((8,1));
    B[genNum-1,0] = 1;
    
    # output (not used)
    C = np.eye(3);
    D = np.zeros((8,1));
    
    #initial gen state
    x0 = np.array([0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]).reshape(-1,1);
    x0[genNum-1] = startValue;
    #x0 = np.random.rand(8,1);

    # perturbation
    u = endValue - startValue;
    U = u*np.ones((1,len(t)));
    
    y = np.zeros((len(t),8));
    
    # system initialization and response
    Xk = np.zeros((8,1));
    
    for k in range(0,len(t)):
        y[k,:] = Xk.T;
        Xk = A@Xk + B*U[0][k];
        
    
    for k in range(0,8):
        y[:,k] = y[:,k] + x0[k];
    
    # plot gene response
    plotGenResponse(y,t);
    
    # return new gene values
    return Xk.T

# plot function
def plotGenResponse(y,t):
    fig, axes = plt.subplots(4, 2, figsize=(10, 8))

    axes = axes.ravel()

    for i in range(8):
        axes[i].plot(t, y[:, i])
        axes[i].set_title(f'GEN {i+1}')
        axes[i].grid(True)

    plt.tight_layout()
    plt.show()
    

genResponse(1,0.9,0.1)