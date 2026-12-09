score = 80
print(score >= 60)
print(score < 60)

score = 80
is_pass = score >= 60
print(is_pass)

score = 80
print(score == 80)

score = 80
print(score == "80")

score = 80
if score >= 60:
    print("축하합니다. 합격입니다")
    
score = 15
if score >= 60:
    print("축하합니다. 합격입니다")
else:
    print("다음 기회에 다시 시도해 주세요")

score = 15
if score >= 90:
    print("축하합니다. 당신은 1급 입니다")
elif score >= 80:
    print("축하합니다. 당신은 2급 입니다")
elif score >= 70:
    print("축하합니다. 당신은 3급 입니다")
elif score >= 60:
    print("축하합니다. 당신은 4급 입니다")
else:
    print("다음 기회에 다시 시도해 주세요")
