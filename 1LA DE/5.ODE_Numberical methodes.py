# ordinery differential equation(ODE)  
#Numberical  methods  for  ODEs  

import os

os.system("cls" if os.name == "nt" else "clear")

GREEN = "\033[92m"
RESET = "\033[0m"

banner = r"""
 ██████╗ ██████╗ ███████╗
██╔═══██╗██╔══██╗██╔════╝
██║   ██║██║  ██║█████╗
██║   ██║██║  ██║██╔══╝
╚██████╔╝██████╔╝███████╗
 ╚═════╝ ╚═════╝ ╚══════╝

  
"""

print(GREEN + banner + RESET)

#........................

import numpy as  np  
from  scipy.integrate import odeint
import matplotlib.pyplot as plt 
t_start =0 
t_stop = 100 
increment = 0.5 
t =np.arange(t_start,t_stop+1,increment)  
x0 = 2 

def diffequ(x,t):
    T =10 
    a=-1/T
    dxdt = a*x
    return dxdt

x = odeint(diffequ,x0,t)

plt.plot(t,x)
plt.title('solution of first order ODE ')
plt.legend()
plt.grid()
# for  print  we  use  plt.show()
plt.show()


