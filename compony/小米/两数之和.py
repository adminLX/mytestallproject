# 给定一个整数数组nums和一个整数目标值target，请你在该数组中找出和为目标值target的那两个整数，并返回它们的数组下标。
# 你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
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
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
    def shujutest(self):
        mytestdict = {}
        mytestdict[8] = 0
        mytestdict[1] = 9
        print(mytestdict)
        mytestlist = []
        mytestlist[0] = 1
        mytestlist[1] = 1
        print(mytestlist)
def addsum(listnum,targat):
    for i in range(len(listnum)):
        for j in range(i+1,len(listnum)):
            if listnum[i] + listnum[j] == targat:
                return [i,j]
#时间复杂度是on的平方  优化一下  通过补数
def find_tar(mylist,target):
    mydict  = {}
    for i , myitem in enumerate(mylist):
        bushu = target - myitem
        if bushu in mydict:
            return [mydict[bushu],i]
        mydict[myitem] = i
    return []






if __name__ == '__main__':
    print(find_tar([1,2,3,4],6))





