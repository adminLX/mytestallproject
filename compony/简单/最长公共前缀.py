# 编写一个函数来查找字符串数组中的最长公共前缀。
# 如果不存在公共前缀，返回空字符串
# ""。
# 示例
# 1：
# 输入：strs = ["flower", "flow", "flight"]
# 输出："fl"
# 示例
# 2：
# 输入：strs = ["dog", "racecar", "car"]
# 输出：""
# 解释：输入不存在公共前缀。
class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        for i in range(len(strs[0])):
            mychar = strs[0][i]
            for j in range(1,len(strs)):
                if i >= len(strs[j]) or strs[j][i] != mychar:
                    return strs[0][:i]
        return strs[0]
    def longcommontwo(self,strtwo):
        if not strtwo:
            return ""
        for i in range(len(strtwo)):
            comparechre = strtwo[0][i]
            for j in range(1,len(strtwo)):
                if i >=len(strtwo[j]) or strtwo[j][i] != comparechre:
                    return strtwo[0][:i]
    def longcommmonthree(self,strthree):
        if not strthree:
            return ""
        for i in range(len(strthree)):
            threechar = strthree[0][i]
            for j in range(1,len(strthree)):
                if i >=len(strthree[j]) or strthree[j][i] != threechar:
                    return strthree[0][:i]
    def longommonfour(self,strfor):
        if not strfor:
            return ""
        try:
            for i in range(len(strfor)):
                forchar = strfor[0][i]
                for j in range(1,len(strfor)):
                    if strfor[j][i] != forchar or i>=len(strfor[j]):
                        return strfor[0][:i]
        except IndexError as i:
            print(i)
            raise

    def longstrfive(self,mystr):
        for i in range(len(mystr)):
            chare = mystr[0][i]
            for j in range(1,len(mystr)):
                if i >=len(mystr[j]) or mystr[j][i] != chare:
                    return mystr[0][:i]
        return ""




if __name__ == '__main__':
    S = Solution()
    print(S.longestCommonPrefix(["flower", "flow", "flight"]))
