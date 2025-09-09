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

def ASTAR(sodinh, adj, h, start, stop):
    OPEN = [start]
    CLOSE = []
    Tn = []
    CHA = [-1] * sodinh
    g = [float('inf')] * sodinh
    f = [float('inf')] * sodinh

    g[start] = 0
    f[start] = h[start][1]

    print(f"CHA = {CHA}")
    print(f"g = {g}")
    print(f"f = {f}")

    while len(OPEN) > 0:
        n = OPEN.pop(0)
        print(f"n = {n}")
        CLOSE.append(n)
        print(f"CLOSE = {CLOSE}")

        if n == stop:
            print(f"Tìm thấy đường đi từ {start} đến {stop}")
            i = stop
            while i != -1:
                print(i, end="<=")
                i = CHA[i]
            print()
            return True

        Tn = []
        for i in range(sodinh):
            if adj[n][i] != 0:
                if i not in OPEN and i not in CLOSE:
                    Tn.append(i)
                    g[i] = g[n] + adj[n][i]
                    f[i] = g[i] + h[i][1]
                    CHA[i] = n
                else:
                    g_new = g[n] + adj[n][i]
                    f_new = g_new + h[i][1]
                    print(f"g_new({i}): {g_new}, f_new({i}): {f_new}")
                    if f_new < f[i]:
                        g[i] = g_new
                        f[i] = f_new
                        CHA[i] = n
                        print(f"Cập nhật CHA[{i}] = {n}, g[{i}] = {g[i]}, f[{i}] = {f[i]}")

        print(f"Tn = {Tn}")
        OPEN = Tn + OPEN
        OPEN = sorted(OPEN, key=lambda x: f[x])
        print(f"OPEN = {OPEN}")
        print(f"CHA = {CHA}")
        print(f"g = {g}")
        print(f"f = {f}")

    print(f"Không tìm thấy đường đi từ {start} đến {stop}")
    return False

if __name__ == "__main__":
    sodinh, adj = readmtk("inputs/astar.adj")
    h = readh("inputs/astar.h")
    ASTAR(sodinh, adj, h, 0, 6)
