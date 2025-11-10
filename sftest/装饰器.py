#写一个装饰器，计算函数执行的时间
import time
def timeer(fun):
    def mysbd(*args,**kwargs):
        start_time = time.time()
        result = fun(*args,**kwargs)
        end_time = time.time()
        print(f"{fun.__name__} run time is {end_time-start_time}")
        return result
    return mysbd
@timeer
def add(n):
    return sum(range(n + 1))

#写一个装饰器用来做公用的捕获异常的函数
def outerme(mystr,list):
    mystr = mystr+'666'
    list = list.__add__([4,5,6])
    print(f"{mystr} {list}")
    def catch_erro(myfun):
        def inner_erro(*args,**kwargs):
            try:
                result = myfun(*args,**kwargs)
                return result
            except Exception as e:
                print(f"{myfun.__name__} has error {e}")
                raise
        return inner_erro
    return catch_erro
@outerme('lixu',[1,2,3])
def zero_erro(a,b):
    return a/b
#装饰器理解：其实目的就是把代码里面公共的部分提取出来，不需要每次都写，然后把要被装饰的函数当做参数传递给装饰函数，
#就相当于给要被装饰的函数上一个马甲，最后返回这个马甲，因为被装饰的函数已经作为参数传递进去了，所以其中的逻辑是不变的
#无论外面怎么上马甲，你只要保证要被包装的那个函数在最里面，然后逐层往外返就行

def zzouter(mz):
    def zouter():
        def outer():
            def inner(*args,**kwargs):
                try:
                    reslute = mz(*args,**kwargs)
                    return reslute
                except Exception as e:
                    print(e)
            return inner
        return outer()
    return zouter()


def testzero(myfun):
    def kk(*args,**kwargs):
        try:
            result = myfun(*args,**kwargs)
            return result
        except  Exception as e:
            print(f"{myfun.__name__} has error {e}")
            raise
    return kk



@zzouter
def zerotst(c,d):
    w = c/d
    return w
#在一个列表里面移除目标值   list  n
def removelist(list,num):
    for i in list:
        if i == num:
            list.remove(i)
    return list


def outer(myfun):
    def inner(*args,**kwargs):
        start_time = time.time()
        result = myfun(*args,**kwargs)
        end_time = time.time()
        print(f'函数执行的时间是+{end_time - start_time}')
        return result
    return inner

@outer
def runtime(a,b):
    c = sum(range(a+b))
    return c





if __name__ == '__main__':
    runtime(1,100)
