class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited_courses = set()
        prerequisities_Map = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            prerequisities_Map[crs].append(pre)
        

        def dfs(crs):
            if crs in visited_courses:
                return False
            if prerequisities_Map[crs] ==[]:
                return True
            
            visited_courses.add(crs)
            for pre in prerequisities_Map[crs]:
                if not dfs(pre):
                    return False
            visited_courses.remove(crs)
            prerequisities_Map[crs] = []

            return True
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
            