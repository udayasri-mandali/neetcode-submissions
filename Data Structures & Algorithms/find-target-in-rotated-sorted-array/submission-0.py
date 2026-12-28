class Solution:
    def search(self, arr: List[int], target: int) -> int:
        left=0
        right=len(arr)-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]==target:
                return mid
            if arr[mid]>=arr[left]:
                if arr[mid]>=target and arr[left]<=target:
                    right=mid-1
                else:
                    left=mid+1
            else:
                if arr[mid]<=target and arr[right]>=target:
                    left=mid+1
                else:
                    right=mid-1
        return -1

            
        