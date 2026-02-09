# pages/graph_list.py

class GraphList:
    def __init__(self, edges, vertices=None, directed=False):
        if vertices is None:
            max_vertex = -1
            for u, v in edges:
                if u > max_vertex: max_vertex = u
                if v > max_vertex: max_vertex = v
            vertices = max_vertex + 1

        self.vertices_num = vertices
        self.directed = directed
        self.adj = [[] for _ in range(self.vertices_num)]

        for u, v in edges:
            self.adj[u].append(v)
            if not self.directed:
                self.adj[v].append(u)

    def distances(self, src):
        if src < 0 or src >= self.vertices_num:
            raise ValueError("src out of range")

        dist = [None] * self.vertices_num
        parent = [None] * self.vertices_num
        seen = [False] * self.vertices_num

        queue = [src]
        seen[src] = True
        dist[src] = 0

        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in self.adj[u]:
                if not seen[v]:
                    seen[v] = True
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    queue.append(v)

        return dist, parent

    def shortest_path(self, src, dst):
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

    def print_list(self):
        print("Adjacency List:")
        for i in range(self.vertices_num):
            print(f"{i}: {self.adj[i]}")