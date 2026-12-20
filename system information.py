import os
import platform
import getpass
import sys

print("os     :",platform.system(), platform.system(), platform.release())
print("Machine  :",platform.machine())
print("Hotname     :",platform.node()) 
print("User       :", getpass.getuser())
print("Python     :", sys.version.split()[0])
print("Current dir:", os.getcwd())

