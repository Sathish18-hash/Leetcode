from collections import defaultdict, deque
from typing import List


class Solution:

    def canFinish(
        self, numCourses: int, prerequisites: List[List[int]]
    ) -> bool:
        graph = defaultdict(list)
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1

        queue = deque(
            course for course in range(numCourses) if in_degree[course] == 0
        )
        completed = 0

        while queue:
            curr = queue.popleft()
            completed += 1
            for nxt in graph[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        return completed == numCourses