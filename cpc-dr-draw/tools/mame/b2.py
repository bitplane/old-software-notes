import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
B = [(2.0, 7.0), (5.0, 9.0)]
j = [('new', 'barbase', lambda s: bar(s, *B))]
for i, n in ((0,'f00'),(2,'f02'),(4,'f04'),(5,'f05'),(6,'f06'),(7,'f07'),(8,'f08'),(9,'f09'),(10,'f10'),(11,'f11'),(12,'f12'),(13,'f13')):
    j.append(('from', n, 'barbase', lambda s, i=i: fill(s, i)))
batch('b2', j)
