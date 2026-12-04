from dbsetup import Database
from connection import Connection

def build_graph(connections):

    graph = {}

    for src, dst, timestamp in connections:
        graph.setdefault(src, {})
        graph[src].setdefault(dst, [])
        graph[src][dst].append(timestamp)

    return graph

def dfs(graph, current, path):

    longest_path = path.copy()

    for neighbor in graph.get(current, {}):

        if neighbor in path:
            continue

        candidate = dfs(graph, neighbor, path + [neighbor])

        if len(candidate) > len(longest_path):
            longest_path = candidate

    return longest_path


def find_longest_path(graph):

    longest_path = []

    for start in graph:

        candidate = dfs(graph, start, [start])

        if len(candidate) > len(longest_path):
            longest_path = candidate

    return longest_path