# pages/matrix_graph.py

class MatrixGraph:
    def __init__(self, edges, vertices, directed=False):
        self.vertices_num = vertices
        self.directed = directed
        self.matrix = [[0 for _ in range(vertices)] for _ in range(vertices)]

        for u, v in edges:
            self.matrix[u][v] = 1
            if not self.directed:
                self.matrix[v][u] = 1

    def distances(self, src):
        n = self.vertices_num
        if src < 0 or src >= n:
            raise ValueError("src out of range")

        dist = [None] * n
        parent = [None] * n
        seen = [False] * n

        queue = [src]
        seen[src] = True
        dist[src] = 0

        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in range(n):
                if self.matrix[u][v] and not seen[v]:
                    seen[v] = True
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    queue.append(v)

        return dist, parent

    def shortest_path(self, src, dst):
        if src == dst and 0 <= src < self.vertices_num:
            return [src]

        dist, parent = self.distances(src)
        if dst < 0 or dst >= self.vertices_num or dist[dst] is None:
            return []

        path = []
        cur = dst
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        return path

    def all_pairs_shortest_paths(self):
        D = []
        for s in range(self.vertices_num):
            dist, _ = self.distances(s)
            D.append(dist)
        return D

    def print_matrix(self):
        print("Adjacency Matrix:")
        for i in range(self.vertices_num):
            for j in range(self.vertices_num):
                print(self.matrix[i][j], end=" ")
            print()