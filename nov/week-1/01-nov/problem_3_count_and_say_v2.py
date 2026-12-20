class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        curr = []
        prev = []

        for _ in range(n):
            if not prev:
                prev.append("1")
                continue

            e = prev[0]
            c = 0
            for digit in prev:
                if e != digit:
                    curr.append(str(c))
                    curr.append(str(e))
                    e = digit
                    c = 1
                else:
                    c += 1

            curr.append(str(c))
            curr.append(str(e))

            prev = curr
            curr = []

        return "".join(prev)
