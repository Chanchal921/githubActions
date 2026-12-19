def addition3(a,b,c):
    return a+b+c

def test_add():
    assert addition3(2,3,4)==9
    assert addition3(1,2,3)==6
    assert addition3(2,8,1)==11
    assert addition3(-1,-2,-3)==-6       