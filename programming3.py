순차검색 o (n)

이진탐색 o(log2 n)

해싱 o(1)

if 조건: 내용

: 는 c언어에서 블록에 해당. 만약 내용이 하나면 : 바로 뒤에 넣어도 됨.

if a> 3: return 3

if a>3:
  return 3

<반복>

while 조건식:
  내용

for 변수 in 문자열, 튜플, 리스트:
  내용


in 뒤에는 복수자료구조가 나옴.
range 수의 리스트를 만들어 줌

for 5 in range(6):


 \\ <for i in range(4) 와 for i in [1,2,3,4] 비교>
                        range함수에서 i 는 인덱싱으로 사용되고, 리스트에서는 원소로 사용됨

  range(초기화, 끝내는 조건, 증가 인수)
range(1,10) => 결과 1~ 9까지 출력됨.

<내장함수>
len()
range()
chr()
ord()
input()
print()

<전역변수>


<모듈>
파일 단위로 작성된 파이썬 코드를 모듈이라고 한다.

iomport test2 \\ 안에 요소 쓰려면 요소 앞에 test2 써야함. ex) test2.fac()
from test2 import f1
from test2 import *  \\ test2 안에 모든 요소 가져오기, 앞에 모듈 이름 안적어도 사용 가능
import test2 as tt \\ test2를 tt로 별명을 지음


