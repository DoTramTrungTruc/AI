def readmtk(filename):
    with open(filename) as f:
        sodinh = int(f.readline())
        print (sodinh)
        adj=[]
        for i in range(sodinh):
            line = list(map(int,f.readline().strip().split()))
            adj.append(line)
            print(line)
    return sodinh, adj
    
def BFS(sodinh, adj, start, stop):
    OPEN = [start]
    CLOSE = []
    CHA=[-1]*sodinh
    print(CHA)
    
    while len(OPEN)>0:
        n=OPEN.pop(0)
        print(f"n ={n}")
        CLOSE.append(n)
        print(f"CLOSE ={CLOSE}")
        if n == stop:
            print(f"Tim thay duong di tu {start}-{stop}")
            i = stop
            while i!= -1:
                print(i, end="<=")
                i = CHA[i]
            return True
        Tn=[]
        for i in range(sodinh):
            if adj[n][i]==1 and i not in OPEN and i not in CLOSE:
               Tn.append(i)
               CHA[i]=n
        print(f"Tn ={Tn}")
        OPEN = OPEN + Tn
        print(f"OPEN ={OPEN}")
        print(f"CHA ={CHA}")
    print(f"Khong tim thay duong di")

if __name__ =="__main__":
   sodinh, adj = readmtk("bfs.mtk")
   BFS(sodinh, adj, 0, 7)