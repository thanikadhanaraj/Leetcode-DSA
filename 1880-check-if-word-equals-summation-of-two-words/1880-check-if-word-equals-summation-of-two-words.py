class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        def word_to_num(word: str) -> int:
            # Convert each character to its 0-indexed alphabet value ('a' -> '0', 'b' -> '1', etc.)
            num_str = "".join(str(ord(char) - ord('a')) for char in word)
            return int(num_str)
            
        return word_to_num(firstWord) + word_to_num(secondWord) == word_to_num(targetWord)
