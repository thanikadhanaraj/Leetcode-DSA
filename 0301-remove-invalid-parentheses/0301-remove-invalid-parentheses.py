from collections import deque

class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        res = []
        visited = {s}
        queue = deque([s])
        found = False

        while queue:
            curr = queue.popleft()
            if self._is_valid(curr):
                res.append(curr)
                found = True
            if found:
                continue

            for i in range(len(curr)):
                if curr[i] not in ("(", ")"):
                    continue
                nxt = curr[:i] + curr[i + 1 :]
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)

        return res

    def _is_valid(self, s: str) -> bool:
        balance = 0
        for c in s:
            if c == "(":
                balance += 1
            elif c == ")":
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0
