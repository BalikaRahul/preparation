# def twoSum(arr,target):
#     l=0
#     r=len(arr)-1
#     while l<r:
#         total =arr[l]+arr[r]
#         if total==target:
#             return l+1,r+1
#         elif total<target:
#             l+=1
#         else:
#             r-=1
#     return -1
# arr=[2,7,11,15] 
# target = 9
# print(twoSum(arr,target))

# def threesum(arr):
#     nums=[]
#     for i in range(len(arr)-2):
#         if arr[i]==arr[i-1]:
#             continue
#         l=0
#         r=len(arr)-1
#         if arr[i]==arr[i-1]:
#             continue
#         while l<r:
#             total = arr[i]+arr[l]+arr[r]
#             if total == 0:
#                 nums.append([arr[i],arr[l],arr[r]])
#                 l+=1
#                 r-=1
#             elif total > 0:
#                 r-=1
#             else:
#                 l+=1
#     return nums
# arr=[-1,0,1,2,-1,-4]
# print(threesum(arr))


# def mergeSort(arr):
#     if len(arr)<=1:
#         return arr
#     else:
#         mid = len(arr)//2
#         left=arr[:mid]
#         right=arr[mid:]
#         i=j=k=0
#         while i<len(left) and j<len(right):
#             if left[i] <right[j]:
#                 arr[k]=left[i]
#                 i+=1
#             else:
#                 arr[k]=right[j]
#                 j+=1
#             k+=1
#         while i<len(left):
#             arr[k]=left[i]
#             i+=1
#             k+=1
#         while j<len(right):
#             arr[k]=right[j]
#             j+=1
#             k+=1
#     return arr
# arr=[2,2,1,2,3]
# print(mergeSort(arr))


# def moveallzeros(nums):
#     l=0
#     r=1
#     while r<len(nums):
#         if nums[r]!=0:
#             nums[l],nums[r]=nums[r],nums[l]
#             l+=1
#         r+=1
#     return nums
# nums=[0,1,0,3,12]
# print(moveallzeros(nums))

# def contianerWithMostWater(nums):
#     l=0
#     r=len(nums)-1
#     maxwater=float('-inf')
#     while l<r:
#         current =min(nums[l],nums[r])*(r-l)
#         maxwater=max(maxwater,current)
#         if  nums[l]<nums[r]:
#             l+=1
#         else:
#             r-=1
#     return maxwater
# nums=[1,8,6,2,5,4,8,3,7]
# print(contianerWithMostWater(nums))



# def trap(height) :
#     total =0
#     l=0
#     lmax=float('-inf')
#     r=len(height)-1
#     rmax =float('-inf')
#     while l<r:
#         if height[l]<height[r]:
#             lmax = max(height[l],lmax)
#             total+=lmax-height[l]
#             l+=1
#         else:
#             rmax=max(height[r],rmax)
#             total+=rmax-height[r]
#             r-=1
#     return total
# height=[2,4,3,5,4,1,4,5,3]
# print(trap(height))



# def maximum_sum(k,nums):
#     freq={}
#     l=0
#     total=0
#     current =0
#     for r in range(len(nums)):
#         current+=nums[r]
#         if nums[r] not in freq:
#             freq[nums[r]]=1
#         else:
#             freq[nums[r]]+=1
#         while r-l+1>k:
#             freq[nums[l]]-=1
#             if freq[nums[l]]==0:
#                 del freq[nums[l]]
#             current-=nums[l]
#             l+=1
#         if len(freq)==k and r-l+1 == k:
#             total = max(current,total)
#     return total
# k=3
# nums=[1,5,4,2,9,9,9]
# print(maximum_sum(k,nums))


# def max_ones(nums):
#     total=0
#     current=0
#     for i in range(len(nums)):
#         if nums[i]==1:
#             current+=1
#         else:
#             current =0
#         total =max(current,total)
#     return total
# nums=[1,1,0,1,1,1]
# print(max_ones(nums))

# def max_ones3(k,nums):
#     total =0
#     current =0
#     l =0
#     for i in range(len(nums)):
#         if nums[i]==0:
#             current+=1
#         while current>k:
#             if nums[l]==0:
#                 current-=1
#             l+=1
#         total=max(total,i-l+1)
#     return total
# nums = [1,1,1,0,0,0,1,1,1,1,0]
# k = 2
# print(max_ones3(k,nums))


# def productlessthank(nums,k):
#     if k<=1:
#         return 0
#     l=0
#     count=0
#     prod=1
#     for i in range(len(nums)):
#         prod*=nums[i]
#         while prod>=k:
#             prod//=nums[l]
#             l+=1
#         count+=(i-l+1)
#     return count
# nums = [10,5,2,6]
# k = 100
# print(productlessthank(nums,k))

# def subarrayswithk(nums,k):
#     def atmost(k):
#         freq={}
#         l=0
#         total=0
#         for r in range(len(nums)):
#             if nums[r] not in freq:
#                 freq[nums[r]]=1
#             else:
#                 freq[nums[r]]+=1
#             while len(freq)>k:
#                 freq[nums[l]]-=1
#                 if freq[nums[l]]==0:
#                     del freq[nums[l]]
#                 l+=1
#             total+=r-l+1
#         return total
#     return atmost(k)-atmost(k-1)
# nums = [1,2,1,2,3]
# k = 2
# print(subarrayswithk(nums,k))

# def fruits(fruit):
#     l=0
#     freq={}
#     total=0
#     for r in range(len(fruit)):
#         if fruit[r] not in freq:
#             freq[fruit[r]]=1
#         else:
#             freq[fruit[r]]+=1
#         while len(freq)>2:
#             freq[fruit[l]]-=1
#             if freq[fruit[l]]==0:
#                 del freq[fruit[l]]
#             l+=1
#         total=max(total,r-l+1)
#     return total
# fruit = [1,2,1]
# print(fruits(fruit))

# def minimumSize(nums,target):
#     l=0
#     total=0
#     mini_num=float('inf')
#     for i in range(len(nums)):
#         total+=nums[i]
#         while total>target:
#             total-=nums[l]
#             l+=1
#         if total==target:
#             mini_num=min(total,i-l+1)
#     return mini_num
# target = 7
# nums = [2,3,1,2,4,3]
# print(minimumSize(nums,target))


# def lengthOfLongestSubstring(s):
#     l=0
#     count=0
#     empty=""
#     d=set()
#     for r in range(len(s)):
#         while s[r] in d:
#             d.remove(s[l])
#             l+=1
#         d.add(s[r])
#         if count < r-l+1:
#             count=r-l+1
#             empty=s[l:r+1] 

#     return count,empty
# print(lengthOfLongestSubstring('banana'))


# def parlindrome(s):
#     l=0
#     r=len(s)-1
#     while l<r:
#         if s[l]!=s[r]:
#             return False
#         l+=1
#         r-=1
#     return True
# def substring(s):
#     i=0
#     n=len(s)
#     ans =''
#     while i<n:
#         j=i
#         ss=''
#         while j<n:
#             ss+=s[j]
#             if parlindrome(ss) and len(ss) >len(ans):
#                 ans=ss
#             j+=1
#         i+=1
#     return ans
# print(substring("banana"))


# def total(s):
#     Total=0
#     for i in range(len(s)):
#         Total+=s[i]
#     return Total

# def subbarray(a,target):
#     ans=[]
#     count=0
#     for i in range(len(a)):
#         s=[]
#         for j in range(i,len(a)):
#             s.append(a[j])
#             if total(s) == target:
#                 count+=1 
#         ans.append(s)

#     return count,ans

# nums = [1,2,3]
# target = 3
# print(subbarray(nums,target))


# def twoSum(target,arr):
#     l=0
#     r=len(arr)-1
#     while l<r:
#         total=arr[l]+arr[r]
#         if total==target:
#             return l,r
#         elif total < target:
#             l+=1
#         else:
#             r-=1
#     return -1
# print(twoSum(10,[1,2,3,4,5,6,7,8,9]))

# def moveZeroAll(nums):
#     l=0
#     r=1
#     while r<len(nums):
#         if nums[r]!=0:
#             nums[l],nums[r]=nums[r],nums[l]
#             l+=1
#         r+=1
#     return nums

# print(moveZeroAll([0,1,2,4,0,5,0]))


# def isSubsequence( s, t):
#     l=0
#     for r in range(len(t)):
#         if l<len(s)and t[r] == s[l] :
#             l+=1
#     return len(s)==l
# s = "abc"
# t = "ahbgdc"
# print(isSubsequence(s,t))


# def fact(n):
#     if n ==1:
#         return 1
#     return n*fact(n-1)
# print(fact(5))


# def total(n):
#     if n==0:
#         return 0
#     return n+total(n-1)
# print(total(5))


# def lengthOfLastWord(s):
#     r=len(s)-1
#     count =0
#     while r>=0:
#         if s[r] == ' ' and count ==0:
#             r-=1
#         elif s[r]!= ' ':
#             count+=1 
#             r-=1
#         else:
#             break
#     return count  
# s='Rahul is a good boy' 
# print(lengthOfLastWord(s))    


# def sortArrayByParity(nums):
#     l=0
#     r=0
#     while r<len(nums):
#         if nums[r]%2==0:
#             nums[l],nums[r]=nums[r],nums[l]
#             l+=1
#         r+=1
#     return nums
# nums=[2,3,4,1]
# print(sortArrayByParity(nums))


# def sortedSquares(nums):
#     arr =[0]*len(nums)
#     l=0
#     r=len(nums)-1
#     for i in range(len(nums)-1,-1,-1):
#         if abs(nums[l])>abs(nums[r]):
#             arr[i]=nums[l]**2
#             l+=1
#         else:
#             arr[i]=nums[r]**2
#             r-=1
#     return arr

# nums=[-4,-1,0,2,3]
# print(sortedSquares(nums))


# def threeSum( nums):
#     nums.sort()
#     # return nums
#     arr=[]
#     for i in range(len(nums)-2):
#         if i>0 and nums[i]==nums[i-1]:
#             continue
#         l=i+1
#         r=len(nums)-1
#         while l<r:
#             total=nums[i]+nums[l]+nums[r]
#             if total==0:
#                 arr.append([nums[i],nums[l],nums[r]])
#                 l+=1
#                 r-=1
#                 while l<r and nums[l]==nums[l-1]:
#                     l+=1
#                 while l<r and nums[r]==nums[r+1]:
#                     r-=1
#             elif total<0:
#                 l+=1
#             else:
#                 r-=1
#     return arr

# nums=[-1, 0, 1, 2, -1, -4]
# print(threeSum(nums))
        



# def maxArea( height):
#     l=0
#     r=len(height)-1
#     total=0
#     while l<r:
#         current = min(height[l],height[r])*(r-l)
#         total=max(current,total)
#         if height[l]<height[r]:
#             l+=1
#         else:
#             r-=1
#     return total 
# height=[1, 8, 6, 2, 5, 4, 8, 3, 7]
# print(maxArea(height))


# def reverseWords( s):
#     s=s.split()
#     l=0
#     r=len(s)-1
#     while l<r:
#         s[l],s[r]=s[r],s[l]
#         l+=1
#         r-=1
#     s=" ".join(s)
    
#     return s

# s='I am a bad boy'
# print(reverseWords(s))




# def threeSumClosest(self, nums, target):
#     nums.sort()
#     closest=float('inf')
#     for i in range(len(nums)-2):
#         l=i+1
#         r=len(nums)-1
#         while l<r:
#             total=nums[i]+nums[l]+nums[r]
#             if abs(total-target)<abs(closest-target):
#                 closest=total
#             if total<target:
#                 l+=1
#             elif total>target:
#                 r-=1
#             else:
#                 return total
#     return closest
class Solution:
    def fourSum(self, nums, target):
        arr = []
        nums.sort()
        n = len(nums)

        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l = i + 1

            while l < n - 2:
                if l > i + 1 and nums[l] == nums[l-1]:
                    l += 1
                    continue

                add = l + 1
                r = n - 1

                while add < r:
                    total = nums[i] + nums[l] + nums[add] + nums[r]

                    if total == target:
                        arr.append([nums[i], nums[l], nums[add], nums[r]])
                        add += 1
                        r -= 1

                        while add < r and nums[add] == nums[add-1]:
                            add += 1

                        while add < r and nums[r] == nums[r+1]:
                            r -= 1

                    elif total < target:
                        add += 1

                    else:
                        r -= 1

                l += 1

        return arr
    
        
        