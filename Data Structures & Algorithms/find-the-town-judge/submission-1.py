class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trust_graph = collections.defaultdict(list)
        trusted_by_graph = collections.defaultdict(list)
        for truster, trustee in trust:
            trust_graph[truster].append(trustee)
            trusted_by_graph[trustee].append(truster)
        candidates = []
        # check people that are trusted by everyone
        for candidate, trusted_by in trusted_by_graph.items():
            if len(trusted_by) == n - 1:
                candidates.append(candidate)
        if not candidates:
            return -1
        # Of those people, check which ones trust nobody
        judge_candidates = []
        for c in candidates:
            if c not in trust_graph:
                judge_candidates.append(c)
        if len(judge_candidates) != 1:
            return -1
        return judge_candidates[0]
        