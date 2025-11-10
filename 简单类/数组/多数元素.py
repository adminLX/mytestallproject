# 给定一个大小为
# n
# 的数组
# nums ，返回其中的多数元素。多数元素是指在数组中出现次数
# 大于 ⌊ n / 2 ⌋ 的元素。
# 你可以假设数组是非空的，并且给定的数组总是存在多数元素。
#
# 示例1：
# 输入：nums = [3, 2, 3]
# 输出：3
# 示例2：
# 输入：nums = [2, 2, 1, 1, 1, 2, 2]
# 输出：2
# 提示：
# n == nums.length
# 1 <= n <= 5 * 104
#  -109 <= nums[i] <= 109
#
# 进阶：尝试设计时间复杂度为
# O(n)、空间复杂度为
# O(1)
# 的算法解决此问题。
def returnnums(mylist):
    cpmpatrnums = len(mylist)
    numcp = cpmpatrnums//2 +1
    for i in range(len(mylist)):
        if mylist.count(mylist[i]) >=numcp:
            return mylist[i]
    return None


print(returnnums([2, 2, 1, 1, 1, 2, 2]))