import numpy as np
import matplotlib.pyplot as plt
import igraph as ig


def genResponseGeneral(edgeList,genNum,startValue,endValue):
    
    # Simulation parameters
    Ts = 0.001;
    nStep = 15;
    time = nStep*Ts;
    t = np.arange(0, time, Ts);
    
    # System model
    G = createGraph(edgeList);
    
    A = np.array(G.get_adjacency(attribute="weight", default=0).data)
    A = A.T;
    n = G.vcount();    

    # Perturbation gen
    B = np.zeros((n,1));
    B[genNum-1,0] = 1;
    
    
    # Initial gen state
    x0 = np.random.rand(n,1);
    x0[genNum-1] = startValue;

    # Perturbation
    u = endValue - startValue;
    U = u*np.ones((1,len(t)));
    
    y = np.zeros((len(t),n));
    
    # System initialization and response
    Xk = np.zeros((n,1));
    
    for k in range(0,len(t)):
        y[k,:] = Xk.T;
        Xk = A@Xk + B*U[0][k];
        
    
    for k in range(0,n):
        y[:,k] = y[:,k] + x0[k];
    
    # Plot gene response
    plotGenResponse(y,t,n);
    
    # Return new gene values
    return Xk.T

# Plot function
def plotGenResponse(y,t,n):

    for i in range(n):
        plt.ion();
        plt.figure();
        plt.plot(t, y[:, i]);
        plt.title(f'GEN {i+1}');
        plt.xlabel("t[s]");
        plt.ylabel("gen_state");
        plt.grid(True);
    
    plt.ioff();
    plt.show();
    
def createGraph(edgeList):
    # Create weighted directed graph
    # When frist node is numerated with 1

    edgeList[:, :2] -= 1;
    
    # Get egdes
    edges = edgeList[:, :2].astype(int).tolist();

    # Get weights
    weights = edgeList[:, 2].tolist();

    # Format graph
    g = ig.Graph(edges=edges, directed=True);

    g.es['weight'] = weights

    return g
    

##---------TEST----------##
edgeList = np.array([[1,4,1.0],
                    [1,5,0.6],
                    [1,6,0.7],
                    [2,4,1.0],
                    [3,4,0.4],
                    [4,3,0.6],
                    [4,8,0.3],
                    [5,6,1.0],
                    [6,7,0.8]]);


genResponseGeneral(edgeList,1,0.1,0.9);
