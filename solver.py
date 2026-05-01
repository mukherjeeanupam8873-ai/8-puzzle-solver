import heapq
import random

GOAL = ((1, 2, 3),
        (4, 5, 6),
        (7, 8, 0))
goal_pos = {}

for i in range(3):
    for j in range(3):
        val = GOAL[i][j]
        goal_pos[val] = (i, j)


def manhattan(state):
    dist = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val == 0:  # ignore blank tile
                continue
            gi, gj = goal_pos[val]
            dist += abs(i - gi) + abs(j - gj)
    return dist


def get_neighbours(state):
    for i in range(0, 3):
        for j in range(0, 3):
            if state[i][j] == 0:
                x, y = i, j
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbours = []

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new = [list(row) for row in state]
            new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
            neighbours.append(tuple(tuple(r) for r in new))
    return neighbours


def a_star_with_manhattan_heuristic(start):
    pq = [(manhattan(start), 0, start)]
    g_cost = {start: 0}
    parent = {start: None}

    while pq:
        hn, gn, state = heapq.heappop(pq)
        if state == GOAL:
            path = []
            curr = state
            while curr:
                path.append(curr)
                curr = parent[curr]
            return path[::-1]
        if gn > g_cost[state]:
            continue
        for nei in get_neighbours(state):
            new_g = gn + 1
            if nei not in g_cost or new_g < g_cost[nei]:
                fn = manhattan(nei) + new_g
                g_cost[nei] = new_g
                parent[nei] = state
                heapq.heappush(pq, (fn, new_g, nei))


def shuffler(times):
    state = GOAL
    prev = None
    for _ in range(times):
        neighbours = get_neighbours(state)
        if prev in neighbours:
            neighbours.remove(prev)
        prev, state = state, random.choice(neighbours)

    return state
