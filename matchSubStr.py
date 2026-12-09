
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        allowed = [[False] * 128 for _ in range(128)]

        for i in range(128):
            allowed[i][i] = True

        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            j = 0

            while j < m:
                a = ord(sub[j])
                b = ord(s[i + j])

                if not allowed[a][b]:
                    break

                j += 1

            if j == m:
                return True

        return False


obj = Solution()

s = "fool3e7bar"
sub = "leet"
mappings = [['e', '3'], ['t', '7'], ['t', '8']]

print(obj.matchReplacement(s, sub, mappings))
