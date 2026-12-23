from collections import defaultdict, deque

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        word_set = set(wordList)
        if endWord not in word_set:
            return []
        
        word_set.discard(beginWord)
        parents = defaultdict(set)
        distance = {beginWord: 0}
        queue = deque([beginWord])
        step = 0
        found = False
        
        # 1. BFS to record shortest distances and valid parent words
        while queue and not found:
            step += 1
            for _ in range(len(queue)):
                curr = queue.popleft()
                chars = list(curr)
                for i in range(len(chars)):
                    orig = chars[i]
                    for code in range(97, 123):
                        chars[i] = chr(code)
                        nxt = "".join(chars)
                        if distance.get(nxt) == step:
                            parents[nxt].add(curr)
                        elif nxt in word_set:
                            word_set.remove(nxt)
                            distance[nxt] = step
                            parents[nxt].add(curr)
                            queue.append(nxt)
                            if nxt == endWord:
                                found = True
                    chars[i] = orig
                    
        # 2. Backtrack from endWord to beginWord to build all valid paths
        res = []
        def backtrack(node: str, path: list[str]):
            if node == beginWord:
                res.append(path[::-1])
                return
            for p in parents[node]:
                path.append(p)
                backtrack(p, path)
                path.pop()
                
        if found:
            backtrack(endWord, [endWord])
        return res
