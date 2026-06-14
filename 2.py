import heapq

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

h = {
    'A': 6,
    'B': 4,
    'C': 3,
    'D': 5,
    'E': 2,
    'F': 1,
    'G': 0
}

def best_first_search(start, goal):
    pq = []                   
    visited = set()
    heapq.heappush(pq, (h[start], start))

    while pq:
        heuristic, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        print("Visited:", node)

        if node == goal:
            print("Goal Found!")
            return

        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (h[neighbor], neighbor))

    print("Goal Not Found")

best_first_search('A', 'G')
