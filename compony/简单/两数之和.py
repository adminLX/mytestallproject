# 给定一个整数数组
# nums
# 和一个整数目标值
# target，请你在该数组中找出
# 和为目标值
# target
# 的那
# 两个
# 整数，并返回它们的数组下标。
#
# 你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
#
# 你可以按任意顺序返回答案。
# 示例
# 1：
#
# 输入：nums = [2, 7, 11, 15], target = 9
# 输出：[0, 1]
# 解释：因为
# nums[0] + nums[1] == 9 ，返回[0, 1] 。
# 示例
# 2：
#
# 输入：nums = [3, 2, 4], target = 6
# 输出：[1, 2]
# 示例
# 3：
#
# 输入：nums = [3, 3], target = 6
# 输出：[0, 1]
class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
    def twoSumTwo(self,nums,target):
        mydict = {}
        for i in range (len(nums)):
            bushu = target - nums[i]
            if bushu in mydict:
                return [i,mydict[bushu]]
            mydict[nums[i]] = i

    def threesunadd(self,mylist,target):
        for i in range(len(mylist)):
            for j in range(i+1,len(mylist)):
                if mylist[i]+mylist[j] == target:
                    return [i,j]
        return []
    def forbushuaddsun(self,mylist,target):
        mydict = {}
        for i in range(len(mylist)):
            bushu = target - mylist[i]
            if bushu in mydict:
                return [mydict[bushu],i]
            mydict[i] = i
    def addnumsix(self,mylist,target):
        for i in range(len(mylist)):
            for j in range(1,len(mylist)):
                if mylist[i] + mylist[j] == target:
                    return [i,j]


    def printmethod(self):
        print(self.twoSum([1, 2, 3, 4, 5, 5], 6))
        print(self.twoSumTwo([1, 2, 3, 4, 5], 6))
if __name__ == '__main__':
    S = Solution()
    S.printmethod()

