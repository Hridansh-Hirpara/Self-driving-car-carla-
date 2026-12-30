import glob
import os
import sys
import time
import math
import threading

number = 0
def table():
	global number
	number = number + 1
	print("8* ", number, "=", 8*number)
	threading.Timer(0.5, table).start()

table()