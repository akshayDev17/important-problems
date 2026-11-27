# Sorting

Code: [sorting.cpp](sorting.cpp), [bucketSort.cpp](bucketSort.cpp).

## Contents
1. [Custom Sorting](#custom_sort)
1. [Bucket Sort](#bucket_sort)

## Custom Sorting<a name="custom_sort"></a>

1. The value returned indicates whether the element passed as first argument is considered to go before the second in the specific strict weak ordering it defines. [Doc link](https://cplusplus.com/reference/algorithm/sort/)
2. In other words, `comp(x,y)` should return true if `x `is supposed to be placed before `y` in the resulting vector.
3. Furthermore from the documentation: *This can either be a function pointer or a function object.*
    1. Usually for comparator, we should pass the class that encompasses the `operator()` member function -> **Function object method**.
        ```cpp
        class cmp{
            public:
            bool operator() (int a, int b){return a < b;}
        };
        ...
        vector<int> vec;
        ...
        sort(vec.begin(), vec.end(), cmp());
        ```
    2. The **function pointer** method involves passing the comparator functions's pointer:
        ```cpp
        bool cmp (int a, int b){return a < b;}
        ...
        vector<int> vec;
        ...
        sort(vec.begin(), vec.end(), cmp);
        ```
        1. This by itself works if cmp is not a member function of some class.
            ```cpp
            bool cmp (int a, int b){return a < b;}
            ...
            int main(){
                vector<int> vec;
                ...
                sort(vec.begin(), vec.end(), cmp);
                ...
                return 0;
            }
            ```
        2. But if the `cmp` has to be included as a member function of the *`Solution`* class, then it cannot be non-static.
        3. This could be avoided if the `cmp` function is written outside the body of `class Solution`.
        4. Another alternative: use the **`lambda format`**: `sort(vec.begin(), vec.end(), [](int a, int b) -> bool {return a < b; });`
4.

## Bucket Sort<a name="bucket_sort"></a>
1. [bucketsort.cpp](bucketSort.cpp)
2. For floating points with no integral part(i.e. in between 0 and 1), the `bucketing function` would be `10*arr[i]`.
