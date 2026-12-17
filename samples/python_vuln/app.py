import os
import sqlite3

def ping(h):
    os.system(f'ping -c 1 {h}')
