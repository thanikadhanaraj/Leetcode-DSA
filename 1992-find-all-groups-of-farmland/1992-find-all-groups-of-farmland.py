from typing import List


class Solution:

  def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
    rows, cols = len(land), len(land[0])
    result = []

    for r in range(rows):
      for c in range(cols):
        # Skip forested land
        if land[r][c] == 0:
          continue

        # Skip if this cell is not the top-left corner of a rectangle
        if (r > 0 and land[r - 1][c] == 1) or (c > 0 and land[r][c - 1] == 1):
          continue

        # Walk down and right from the top-left corner to find the bottom-right corner
        bottom_r, right_c = r, c
        while bottom_r + 1 < rows and land[bottom_r + 1][c] == 1:
          bottom_r += 1
        while right_c + 1 < cols and land[r][right_c + 1] == 1:
          right_c += 1

        result.append([r, c, bottom_r, right_c])

    return result
