class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i] = min length of a prefix of t containing s[:i]
        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pref[i + 1] = j

        if pref[n] <= m:
            return True

        # suff[i] = max start index in t such that t[suff[i]:] contains s[i:]
        suff = [-1] * (n + 1)
        suff[n] = m
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                break
            suff[i] = k
            k -= 1

        for i in range(n):
            if pref[i] < suff[i + 1]:
                return True

        return False
