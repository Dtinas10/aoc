class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False  
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def read_points(filename):
    points = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            x_str, y_str, z_str = line.split(",")
            points.append((int(x_str), int(y_str), int(z_str)))
    return points


def build_pair_list(points):
    pairs = []
    n = len(points)
    for i in range(n):
        x1, y1, z1 = points[i]
        for j in range(i + 1, n):
            x2, y2, z2 = points[j]
            dx = x1 - x2
            dy = y1 - y2
            dz = z1 - z2
            dist2 = dx * dx + dy * dy + dz * dz 
            pairs.append((dist2, i, j))
    return pairs


def main(filename,connections):
    points = read_points(filename)
    n = len(points)

    pairs = build_pair_list(points)
    pairs.sort(key=lambda t: t[0])

    dsu = DSU(n)
    max_pairs = min(connections, len(pairs))

    for k in range(max_pairs):
        _, i, j = pairs[k]
        dsu.union(i, j)

    comp_sizes = {}
    for i in range(n):
        root = dsu.find(i)
        comp_sizes[root] = comp_sizes.get(root, 0) + 1

    sizes = sorted(comp_sizes.values(), reverse=True)

    if len(sizes) < 3:
        for i in range(len(sizes),3):
            sizes.append(1)
        # raise RuntimeError("Impossilbe, less than 3 cables.")

    a, b, c = sizes[0], sizes[1], sizes[2]
    answer = a * b * c

    print("Components:", sizes[:3])
    print("Result:", answer)


def main2(filename):  
    points = read_points(filename)
    n = len(points)

    pairs = build_pair_list(points)
    pairs.sort(key=lambda t: t[0])

    dsu = DSU(n)

    components = n
    last_i = last_j = None

    for _, i, j in pairs:
        if dsu.union(i, j):
            components -= 1
            last_i, last_j = i, j
            if components == 1:   
                break

    if components != 1:
        raise RuntimeError("Error.")

    x1 = points[last_i][0]
    x2 = points[last_j][0]
    answer = x1 * x2

    print("Last Pair:", points[last_i], points[last_j])
    print("X's:", x1, x2)
    print("Result:", answer)



if __name__ == "__main__":
    connections = 1000
    filename = "8/input.txt"
    main(filename, connections)
    print("---------")
    main2(filename)