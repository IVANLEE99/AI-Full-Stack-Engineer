
# 输入: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

# 输出: [["bat"],["nat","tan"],["ate","eat","tea"]]
class Solution:
    # 使用map函数将字符串转换从小到大排序
    # 字典{
    #   key: 排序后的字符串
    #   value: []
    # }
    # 把字典转换为列表
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result = {}
        for str in strs:
           str_result = sorted(str)
           str_result_key = ''.join(str_result)
           if str_result_key not in result:
               result[str_result_key] = []
           result[str_result_key].append(str)
        return list(result.values())
            


# str='tea'
# print(sorted(str))

s = Solution()
strs = ["eat","tea","tan","ate","nat","bat"]
test_result = s.groupAnagrams(strs)
print(test_result)

strs2 = ["cab","tin","pew","duh","may","ill","buy","bar","max","doc"]
test_result2 = s.groupAnagrams(strs2)
print(test_result2)