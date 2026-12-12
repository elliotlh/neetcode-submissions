class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        required_by = collections.defaultdict(list)
        in_degree = [0] * numCourses
        for a, b in prerequisites:
            required_by[b].append(a)
            in_degree[a] += 1
        q = collections.deque([course_id for course_id, degree in enumerate(in_degree) if degree == 0])
        course_order = []
        while q:
            course = q.popleft()
            course_order.append(course)
            for c in required_by[course]:
                in_degree[c] -= 1
                if in_degree[c] == 0:
                    q.append(c)
        return course_order if len(course_order) == numCourses else []