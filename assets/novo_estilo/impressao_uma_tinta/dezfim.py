import os,papel
from multiprocessing import Pool
T=[('1C4A9C',(232,225,213)),('6B2A94',(240,224,232)),('C2222C',(244,224,208)),('0B6647',(224,234,212)),('D6481A',(249,230,184)),('0A5E86',(214,231,236))]
def f(i):
    o=papel.papel;papel.papel=lambda s:o(s,T[i][1]);papel.imprime(f'g10/{i+1}.png',T[i][0],f'f10/{i+1}.png',seed=20+i);papel.papel=o
if __name__=='__main__':
    os.makedirs('f10',exist_ok=True);Pool(3).map(f,range(6))
