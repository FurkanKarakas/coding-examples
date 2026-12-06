"""
https://leetcode.com/problems/valid-arrangement-of-pairs/submissions/2210916727/

Eulerian path: A trail that uses every edge of a graph exactly once.
Eulerian circuit: An Eulerian path that starts and ends at the same vertex.

The input pairs represent directed edges, and duplicate pairs are allowed.
Therefore, they describe a directed multigraph rather than a simple directed
graph.

In directed graphs, an Eulerian path requires either no degree imbalance or
exactly one vertex with outdegree = indegree + 1 and one with indegree =
outdegree + 1, while all other vertices have equal in- and outdegrees.

Hierholzer's algorithm:
Start from the required start vertex.
Repeatedly follow unused outgoing edges until no edge remains.
Append each vertex while backtracking (post-order DFS).
Reverse the appended vertices to obtain the Eulerian path.
"""


from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        edges = defaultdict(list)
        inDegree, outDegree = defaultdict(int), defaultdict(int)

        # Build the adjacency list and track in-degrees and out-degrees
        for a, b in pairs:
            edges[a].append(b)
            inDegree[b] += 1
            outDegree[a] += 1

        result = []

        def dfs(node: int) -> None:
            while edges[node]:
                nei = edges[node].pop()
                dfs(nei)
            result.append(node)

        # Find the start node (outDegree == 1 + inDegree)
        startNode = -1
        for node in outDegree:
            if outDegree[node] == inDegree[node] + 1:
                startNode = node
                break

        # If no such node exists, start from the first pair's first element
        if startNode == -1:
            startNode = pairs[0][0]

        # Start DFS traversal
        dfs(startNode)

        # Reverse the result since DFS gives us the path in reverse
        result.reverse()

        # Construct the result pairs
        pairedResult = [
            [result[i - 1], result[i]] for i in range(1, len(result))
        ]

        return pairedResult


if __name__ == "__main__":
    solution = Solution()
    pairs = [[5, 1], [4, 5], [11, 9], [9, 4]]
    result = solution.validArrangement(pairs)
    print(result)  # Output: [[11, 9], [9, 4], [4, 5], [5, 1]]
