nums = [3,2,4]
target = 6
print(nums, target)
for i in range(len(nums)-1):
    for j in range(i+1, len (nums)):
         s=nums[i]+ nums[j]
         if s==target:
              print(i, j)
              
