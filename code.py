from collections import deque

# Number of test cases
T = int(input())

for _ in range(T):

    # Number of cities and number of main roads
    n, m = map(int, input().split())

    # Store main roads
    graph = [set() for _ in range(n + 1)]

    # Read main roads
    for _ in range(m):
        u, v = map(int, input().split())
        graph[u].add(v)
        graph[v].add(u)

    # Rust's starting city
    s = int(input())

    # Distance from Rust's city
    distance = [-1] * (n + 1)
    distance[s] = 0

    # Cities that have not been visited yet
    unvisited = set(range(1, n + 1))
    unvisited.remove(s)

    # BFS
    queue = deque()
    queue.append(s)

    while queue:

        current = queue.popleft()

        # Check every unvisited city
        for city in list(unvisited):

            # No main road means there is a village road
            if city not in graph[current]:

                distance[city] = distance[current] + 1

                queue.append(city)

                unvisited.remove(city)

    # Print answer except source city
    result = []

    for city in range(1, n + 1):
        if city != s:
            result.append(str(distance[city]))

    print(" ".join(result))