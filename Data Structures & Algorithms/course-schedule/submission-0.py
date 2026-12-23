class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        premap = {}
        for crs, pre in prerequisites:
            if crs not in premap:
                premap[crs] = []
            premap[crs].append(pre)
        
        visit = set()

        def dfs(crs):
            if crs in visit:
                return False
            if crs not in premap:
                return True

            visit.add(crs)
            for pre in premap[crs]:
                if not dfs(pre):
                    return False
            visit.remove(crs)
            premap.pop(crs)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True