# 给你一个字符串数组
# words ，请你找出所有在
# words
# 的每个字符串中都出现的共用字符（包括重复字符），并以数组形式返回。你可以按
# 任意顺序
# 返回答案。
#
#
# 示例
# 1：
#
# 输入：words = ["bella", "label", "roller"]
# 输出：["e", "l", "l"]
# 示例
# 2：
#
# 输入：words = ["cool", "lock", "cook"]
# 输出：["c", "o"]
#
# 提示：
#
# 1 <= words.length <= 100
# 1 <= words[i].length <= 100
# words[i]
# 由小写英文字母组成
class Solution(object):
    def commonChars(words):
        if not words:
            return []

        # 从第一个单词中获取候选字符
        first_word = words[0]
        common = []

        for char in first_word:
            # 检查当前字符是否在所有单词中都存在
            all_contain = True
            # 遍历其他所有单词
            for other_word in words[1:]:
                if char not in other_word:
                    all_contain = False
                    break
            # 如果所有单词都包含该字符，就添加到结果中
            # 同时从其他单词中移除一个该字符（避免重复计算）
            if all_contain:
                common.append(char)
                # 移除其他单词中的一个该字符
                for i in range(1, len(words)):
                    words[i] = words[i].replace(char, "", 1)

        return common


if __name__ == '__main__':
    s = Solution()
    print(s.commonChars(["bella", "label", "roller"]))