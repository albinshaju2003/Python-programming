def is_positive(num):
    result=True

    result=num>0


    return result


assert is_positive(8)==True,"test case failed"

assert is_positive(-9)==False,"test case failed"

assert is_positive(1)==True,"test case failed"

assert is_positive(-1)==False,"test case failed"
