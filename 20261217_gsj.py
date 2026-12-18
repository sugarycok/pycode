a_tuple = (1,2,3,"hello")
print("a_tuple:",a_tuple)
print(type(a_tuple))

b_tuple = (2,3,4,"hello")
print("a_tuple:",b_tuple)
print(type(b_tuple))

##튜플 인덱싱 및 슬라이싱 (0,1,2) 순서가 아님
print("b_tuple[0]:",b_tuple[0])
print("b_tuple[:2]:",b_tuple[:2])

##튜플 값 변경
b_tuple[0] = 10