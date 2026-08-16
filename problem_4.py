import sys
import os

from itertools import combinations_with_replacement
from itertools import permutations

#returns the largest palindrome made from a six-digit product of three-digit numbers
def return_palindrome_sixd(void) -> int:
    comb = combinations_with_replacement([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], 3)
    max_palindrome = 0

    for c in comb:
        l_list = []

        for num in c:
            l_list.append(num)

        perm = permutations(l_list)
        
        for p in perm:
            p = list(p)
            b_half = str(int(''.join(str(num) for num in p)))

            if p[0] == 0:
                b_half = b_half.zfill(3)

            if b_half[2] != '0':
                f_half = int(str(b_half)[::-1]) * (10**3)

                t_palindrome = f_half + int(b_half)

                for x in range(1000, 100, -1):
                    if (t_palindrome % x) == 0:
                        p_answ = int(t_palindrome / x)

                        if len(str(p_answ)) == 3:
                            if t_palindrome > max_palindrome:
                                max_palindrome = t_palindrome

    return max_palindrome

if __name__ == "__main__":
    print(return_palindrome_sixd(void=vars))