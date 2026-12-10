class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        track_s={}
        if len(s) != len(t):
            return False
        for i in s:
            if i in track_s:
                track_s[i] = track_s[i]+1
            else:
                track_s[i] = 1
        for j in t:
            if j not in track_s or track_s[j] != t.count(j):
                # print(track_s[j] == t.count(j),t.count(j),j, track_s)
                return False
        return True

