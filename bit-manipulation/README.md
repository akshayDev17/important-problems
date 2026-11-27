# Bit Manipulation

Code: [bitBuiltins.cpp](bitBuiltins.cpp), [sampleBitset.cpp](sampleBitset.cpp).

## Contents
1. [All possible subsets](#all_possible_subsets)
1. [Bit Set and Builtin Popcount](#bit_set)
1. [Bit library C++](#bit)
1. [Builtin Functions GCC Compiler](#gcc_builtin_functions)
1. [Mod vs Bitwise operators](#mod_vs_bitwise_operators)
1. [Bit Tricks](#bit_tricks)
1. [Knapsack using bitset](#bitset_knapsack)
1. [Number of triangles in a given graph](#num_triangles_in_graph)

## All possible subsets<a name="all_possible_subsets"></a>
```cpp
int len = 1 << numsSize; // the number of subsets is 2 ^ |S|
for(int i = 0; i < len; i++){ //iterate over every subset
    int subtotal = 0;
    for(int j = 0; j < numsSize; j++){ //iterate over every nums element
        if((1 << j) & i){ //check if nums element is in subset
            // enter code here
        }
    }
}
```

## Bit Set and Builtin Popcount<a name="bit_set"></a>
**`#include<bitset>`**
1. Bit set : Stores the M-bit representation of a given number.(`bitset<32> varname(a)`, if a = 7, `varname = 00000000000000000000000000000111`, 32 bits since 32 was given)
    1. `varname.count()` returns 3 --> `count()` returns the number of set bits.
    2. fetching count without declaring a variable: `bitset<32>(a).count()`
    3. `cout` is supported: `cout << varname;` = `00000000000000000000000000000111`
    4. this M number can **easily exceed 64**, it can be something like 365.
2. space taken is less than bool[n] and vector bs[n], `n` must be known at compile time(or declare `bitset<32>`).
3. Bitset stores the same information in compressed manner the operation on bitset are faster than that of array and vector.
4. `bs[3]` shows bit at index `3` of bitset bs just like a simple array(index `3` means the **`4th bit`** and not the `index` in the array sense).
5. We can construct a bitset using integer number as well as binary string: `bitset<8>string("11100")` = `00011100`
6. [Documentation](https://en.cppreference.com/w/cpp/utility/bitset) page shows the operators supported by this class.

## Bit library C++<a name="bit"></a>
1. [`#include<bit>`](https://en.cppreference.com/w/cpp/header/bit)
2. refer to the functions: 
<img src="bitLibraryCpp.png" />

## Builtin Functions GCC Compiler<a name="gcc_builtin_functions"></a>
**Note:** For all of the functions listed below, no need to import anything.
1. `__builtin__popcount(a)` returns the number of set bits in a, a: unsigned (short, int, char, long).
    1. for `unsigned long long` or `long long`, use `__builtin_popcountll(a)`.
2. `__builtin_parity(x)` - returns true(1) if odd number of set bits(odd parity) else 0. use `__builtin_parityl(x)` and `__builtin_parityll(x)`  for `long` and `long long` datatypes.
3. `__builtin_clz(x)` - returns count of leading number of 0's in bit-representation. use `__builtin_clzl(x)` and `__builtin_clzll(x)`  for `long` and `long long` datatypes.
4. `__builtin_ctz(x)` - returns count of trailing number of 0's in bit-representation. use `__builtin_ctzl(x)` and `__builtin_ctzll(x)`  for `long` and `long long` datatypes.

## Mod vs Bitwise operators<a name="mod_vs_bitwise_operators"></a>
1. `n << 1` better than `2*n`
2. `n & 1` better than `n%2`

## Bit Tricks<a name="bit_tricks"></a>
1. rightmost set bit of a number: `n & ~(n-1)`.
    1. rightmost set bit means that there are only 0's after it in the bit representation of n.
    2. hence `n = ----1000...`, for n-1 that 1 will be carried over to previous positions, thus making these trailing zeros to ones. \
    `n-1 = ----0111...(all 1's)`, now complementing `n-1` will make that carried-over bit set, and the trailing ones(which were trailing zeros initially, to `0's`)
    3. now obviously `n & n-1` will give a number whose ONLY set bit is the rightmost set bit of n.
2. Int to Hex and Hex to Int
    1. ```cpp
       int x=942; stringstream ss;ss << hex << x; 
       string res = ss.str();
       cout << "0x" << res << endl; // prints 0x3ae
       ```
    2. ```cpp
       string s="0x3ae"; stringstream ss;ss << std::hex << s; 
       int x; ss >> x;
       cout << x << endl; // print 942
       ```
    3. Hex is an I/O manipulator(`#include<iostream>`) that takes reference to an I/O stream as parameter and returns reference to the stream(`#include <sstream>`) after manipulation.
3. COUNT DISTINCT ALPHABETS FROM LEFT AND RIGHT:
    1. **Required condition: either all are lowercase or all are uppercase.**
    2. 'a' - bit 0, 'b' - bit 1.... 'z' - bit 26
    3. ```cpp
        int l = 0;
        int n = s.length();vector<int> left(n, 0), right(n, 0);
        for(int i=0;i<n;i++){l |= (1 << (s[i]-'a')); left[i] = __builtin_popcount(l);}
        for(int i=n-1;i>=0;i--){r |= (1 << (s[i]-'a')); right[i] = __builtin_popcount(r);}
        ```
4. Gray Code
    1. Cyclic permutation where `arr[i]` and `arr[i+1]` have only one bit different, and `arr[0]` and `arr[(1<<n)-1]` have only one bit different.
    2. ```cpp
        vector<int>temp(1<<n),ans(1<<n);
        int ind=0;
        for(int i=0;i<(1<<n);i++){
            temp[i]=i^(i>>1);
            if(temp[i]==start){
                ind=i;
            }
        }
        for(int i=0;i<(1<<n);i++){
            ans[i]=temp[ind++%(1<<n)];
           
        }
       ```
    3. **Why this works?**
        1. lets take a number of the form a.b.c , where a,b,c, all are bits.
        2. Case-1: c=0, then current index = a.b.0 , next index = a.b.1, current number = a.b.0 ^ 0.a.b = a.a^b.`b` , next number = a.b.1 ^ 0.a.b = a.a^b.b^1 = a.a^b.`~b` . Hence we have the last bit changed.
        3. Case-2: c=1,b=0,a=1(atleast one bit after msb is unset), current index = 1.0.1, current number = 1.0.1 ^ 0.1.0 = 1.`1`.1 , next index = 1.1.0, next number = 1.1.0 ^ 0.1.1 = 1.`0`.1. Hence the middle bit, i.e. *the first 0 from right*, is changed.
        4. Case-3: a=1,b=1,c=1(*all bits are set*), current index = `0`.1.1.1, **current number = 1.1.1 ^ 0.1.1 = `0`.1.0.0** , next index = 1.0.0.0, **next number = 1.0.0.0 ^ 0.1.0.0 = `1`.1.0.0**. Hence again, *the first 0 from right*, is changed.
        5. Possible reason for the above observation: if 1 is added, the first zero from right is the position where *carrying over* stops, and it itself flips to 1.
            - bits further left of this bit remain unaffected(hence shift xoring doesn't affect positions on the left of this 0 bit).
            - the bit xored with 0 is itself, whereas the bit xored with 1 is the complementary.
            - hence, when the next index is xored, the result at this position will be the complementary of the bit at this position obtained from xoring the previous index.
            a.b.c.0.1.1-->a.b^a.c^b.`0^c`.1.0 , a.b.c.1.0.0 --> a.b^a.c^b.`1^c`.0^1.0^0
            - we right shift instead of left shift, because left shift will produce another different bit, at the new MSB position(`0`.1.b.c.0.1.1 ----> `1`.b.c.0.1.1.1).
            - right shifting causes the previous-index's MSB to become 0, hence now xoring would give back the original MSB value(`1`.a.b.c.... ---> `0`.1.a.b.c....., XOR = `1`.~a.a^b.b^c.....).
            
5. Bit length of iterator(i: 1...n)
    1. Whenever going from 2^n-1 to 2^n , the length increases.
    2. staying in between 2^(n-2)...2^n-1 , the length remains the same.
    3. ```cpp
        int len = 0;
        for(int i=1;i<=10;i++){
            if(i & (i-1) == 0){
                // this captures the 2^n-1 ---> 2^n change
                len++;
            }
            cout << "Bit length for " << i << " is " << len;
        }
       ```
6. Leftmost set bit of a number: 
    1. simply find log to the base-2
    2. its because a number **set at the m'th position** will always be between two consecutive powers of 2:
        1. `n < (1 << m+1) && n >= (1 << m)`, **`log2(n)==m`**.

## Knapsack using bitset<a name="bitset_knapsack"></a>
1. your given `N <= 1000` items, each with weight `w[i]`, such that `w[i] <= 1000000000`, and also a value `W`. Find if its possible to form a bag having weight exactly equal to `W`.
2. Solution: for each w[i], all bags with weights between w[i] and W can be formed if w[W-i] can be formed.
```cpp
int maxW = 1000000001;
bool numWays(vector<int> w, int W){
    int n = w.size();
    bitset<maxW> bs;
    bs[0] = true; // a bag with 0 weight can be formed by selecting no item
    /*
    Initial approach:
    vector<bool> can(W+1, false);
    can[0]=true; // a bag with 0 weight can be formed by selecting no item
    for(int i=0;i<n;i++){
        for(int j=W;j>=w[i];j--){
            if(can[j-w[i]]) can[j]=true;
        }
    }
    return can[W];
    */
    for(int i=0;i<n;i++){
        bs = bs | (bs << w[i]);
        /*
        with weight=m is possible, bs[m]=1 else 0.

        maxW = 10, W = 5
        00000000001 (bs[0] = true)

        x=2
        00000000101(same as 00000000001 | (00000000001 << 2 = 00000000100))
        i-th bit + 2 would mean that all i+2(bs[i]=1) are made possible, which is nothing but shifting `bs` by 2.

        x=3
        3,3+2 would be set
        00000101101(same as 00000000101 | (00000000101 << 3 = 00000101000))
                            00000101000
        */
    }
    return bs[W];
}
```

## Number of triangles in a given graph<a name="num_triangles_in_graph"></a>
1. Given a graph with N<=2000 vertices, count triangles (a,b,c).
2. Solution:
    1. for each vertex(`a`), check its adjancency list(`l1`).
    2. for each element(`b`) in this adjacency list, check its adjancency list(`l2`).
    3. the common vertices(`c`) in `l1` and `l2` will form a triangle.
    4. these common vertices can be found by **bitmasking** the **adjacency lists `l1` and `l2`** and counting the set bits of the **bitwise and** of these masks.
    5. for each vertex, all masks would be declared of the form: `bitset<2001>bs;`
        ```cpp
        /*
        lets say for convenience, N <= 10
        1 = {2,3,4,7,8}  -> 00110011100
        2 = {1,3,5,7,10} -> 10010101010 , AND = 00010001000, count=2
        ...

        1 = {2,3,4,7,8}  -> 00110011100
        3 = {1,2,4,5}    -> 00000110110, AND = 0000010100, --> triangle (1,2,3) gets counted twice
        ...

        2 = {1,3,5,7,10} -> 10010101010
        3 = {1,2,4,5}    -> 00000110110, AND = 0000000010, --> triangle (1,2,3) gets counted thrice
        ...
        */
        ```
    6. the actual answer would be `SUM/3`, since all triangles would be triple-counted. `(a,b  b,c  a,c)`
