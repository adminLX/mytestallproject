# 给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。
#
# 你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
#
# 你可以按任意顺序返回答案。
def addnum(mylist,target):
    mydict = {}
    for i in range(len(mylist)):
        bushu = target - mylist[i]
        if bushu in mydict:
            return [mydict[bushu],i]
        mydict[mylist[i]] = i
    return []
#********
#这个易错点就是要注意   return返回的一定要是mydict[bushu] 因为你存入字典的内容是value和i
#另外一个易错点就是要注意  存入字典的数据mydict[mylist[i]]  这里面不是mydict[i] = i  因为这个key啊是mylist[i]的具体值
#********

print(addnum([1, 2, 3, 4, 5, 6], 6))


