import  numpy as  np  
import  math  
from colorama  import  Fore ,init
init()
import  time  
z1 = 3+4j
z2 = 2-5j
print(f"{Fore.RED}[+]z1*z2:\n{Fore.CYAN}{z1*z2}")
#z1 conjugate
mag_z1 = abs(z1)
mag_z2 =abs(z2)
print(f"{Fore.RED}[+]abs:\n{Fore.BLUE}mag_z1:{int(mag_z1)}\n mag_z2:{int(mag_z2)}\n magz1*magz2:{int(mag_z1*mag_z2)}")

import cmath
ph_z1 = cmath.phase(z1)
print(f"{Fore.GREEN}[+] phase z1:\n{Fore.CYAN}{ph_z1}")

