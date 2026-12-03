class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)


        for u, v, t in times:
            graph[u].append((v, t))

        q = []

        heapq.heappush(q, (0, k))

        seen = set()
        while q:

            time, next_node  = heapq.heappop(q)

            

            if next_node in seen:
                continue

            seen.add(next_node)
            if len(seen) == n:
                return time
            for neigh, neigh_time in graph[next_node]:
                if neigh in seen:
                    continue

                heapq.heappush(q, (time + neigh_time, neigh))

        return -1