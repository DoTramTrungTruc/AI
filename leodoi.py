def readmtk(filename):
    with open(filename) as f:
        sodinh = int(f.readline())
        print("Số đỉnh:", sodinh)
        adj = []
        for i in range(sodinh):
            line = list(map(int, f.readline().strip().split()))
            adj.append(line)
            print(line)
    return sodinh, adj

def readh(filename):
    h = []
    with open(filename) as f:
        sodinh = int(f.readline())
        for _ in range(sodinh):
            parts = list(map(int, f.readline().strip().split()))
            h.append(parts)
    return h

def checkin(arr, val):
    return val in arr

def HillClimbingSearch(sodinh, adj, h, start, stop):
    OPEN = [start]
    CLOSE = []
    Tn = []
    CHA = [-1] * sodinh

    print(f"CHA = {CHA}")

    while len(OPEN) > 0:
        curr = OPEN.pop(0)
        print(f"curr = {curr}")
        CLOSE.append(curr)
        print(f"CLOSE = {CLOSE}")

        if curr == stop:
            print(f"Tìm thấy đường đi từ {start} đến {stop}")
            i = stop
            while i != -1:
                print(i, end="<=")
                i = CHA[i]
            print()
            return True

        Tn = []
        for i in range(sodinh):
            if adj[curr][i] == 1 and not checkin(OPEN, i) and not checkin(CLOSE, i):
                Tn.append(i)
                CHA[i] = curr

        # Sắp xếp tăng theo heuristic
        Tn = sorted(Tn, key=lambda x: h[x][1])
        print(f"Tn = {Tn}")

        OPEN = Tn + OPEN
        print(f"OPEN = {OPEN}")
        print(f"CHA = {CHA}")

    print(f"Không tìm thấy đường đi từ {start} đến {stop}")
    return False

if __name__ == '__main__':
    sodinh, adj = readmtk('inputs/leodoi.adj')
    h = readh('inputs/leodoi.h')
    HillClimbingSearch(sodinh, adj, h, 0, 8)
