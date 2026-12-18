class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        ans = [""] * len(s)
        for char, idx in zip(s, indices):
            ans[idx] = char
        return "".join(ans)
