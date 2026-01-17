import itertools
students=['김민종', '윤여준', '장영훈', '김영훈', '김다소']
snacks=['말보루', '레종 휘바', '시트로웨이브']

result=itertools.zip_longest(students, snacks, fillvalue='vape')
print(list(result))
