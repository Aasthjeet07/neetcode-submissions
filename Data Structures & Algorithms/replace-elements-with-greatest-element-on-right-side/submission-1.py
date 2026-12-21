class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        r = -1
        for i in range(len(arr)-1, -1, -1):
            curr = arr[i]
            arr[i] = r
            r = max(r, curr)

        return arr
