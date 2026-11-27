# GeeksforGeeks

GeeksforGeeks problems from across every topic, in shuffled order. Try to name the technique before opening the notes.

| # | Problem | Notes |
|---|---|---|
| 1 | [Sliding Window Maximum (maximum of all subarrays of size k)](https://www.geeksforgeeks.org/dsa/sliding-window-maximum-maximum-of-all-subarrays-of-size-k/) | [notes](#gfg-sliding-window-max) |
| 2 | [Minimum swaps for bracket balancing](https://www.geeksforgeeks.org/dsa/minimum-swaps-bracket-balancing/) | [notes](#gfg-bracket-swaps) |
| 3 | [Count of permutations such that sum of K numbers from given range is even](https://www.geeksforgeeks.org/dsa/count-of-permutations-such-that-sum-of-k-numbers-from-given-range-is-even/) | [notes](#gfg-even-sum-permutations) |
| 4 | [Mirror Tree](https://practice.geeksforgeeks.org/problems/mirror-tree/1) | [notes](#gfg-mirror-tree) |

<details>
<summary>Full table (spoilers: the folder each problem used to live in)</summary>

| # | Problem | Old folder | Files |
|---|---|---|---|
| 1 | [Sliding Window Maximum (maximum of all subarrays of size k)](https://www.geeksforgeeks.org/dsa/sliding-window-maximum-maximum-of-all-subarrays-of-size-k/) | DEqueue | [sliding_window_maximum.cpp](sliding_window_maximum.cpp), [sliding_window_maximum_tests.txt](sliding_window_maximum_tests.txt) |
| 2 | [Minimum swaps for bracket balancing](https://www.geeksforgeeks.org/dsa/minimum-swaps-bracket-balancing/) | greedy | [minimum_swaps_for_bracket_balancing.cpp](minimum_swaps_for_bracket_balancing.cpp) |
| 3 | [Count of permutations such that sum of K numbers from given range is even](https://www.geeksforgeeks.org/dsa/count-of-permutations-such-that-sum-of-k-numbers-from-given-range-is-even/) | arrays | — |
| 4 | [Mirror Tree](https://practice.geeksforgeeks.org/problems/mirror-tree/1) | trees | [mirror_tree.cpp](mirror_tree.cpp), [mirror_tree_tests.txt](mirror_tree_tests.txt) |

</details>

---

## Sliding Window Maximum (maximum of all subarrays of size k)<a name="gfg-sliding-window-max"></a>

1. Given an array and an integer **K**, find the maximum for each and every contiguous subarray of size k.

2. **Examples :** 

   ```bash
   Input: arr[] = {1, 2, 3, 1, 4, 5, 2, 3, 6}, K = 3 
   Output: 3 3 4 5 5 5 6
   Explanation: 
   Maximum of 1, 2, 3 is 3
   Maximum of 2, 3, 1 is 3
   Maximum of 3, 1, 4 is 4
   Maximum of 1, 4, 5 is 5
   Maximum of 4, 5, 2 is 5 
   Maximum of 5, 2, 3 is 5
   Maximum of 2, 3, 6 is 6
   
   Input: arr[] = {8, 5, 10, 7, 9, 4, 15, 12, 90, 13}, K = 4 
   Output: 10 10 10 15 15 90 90
   Explanation:
   Maximum of first 4 elements is 10, similarly for next 4 
   elements (i.e from index 1 to 4) is 10, So the sequence 
   generated is 10 10 10 15 15 90 90
   ```





### Solution

1. [CODE](sliding_window_maximum.cpp) , [TEST](sliding_window_maximum_tests.txt)

2. construct a deque for the first i=0 to i=k-1 elements, such that it contains indices of those elements that are greater than all the elements in their right, for this particular window.

   1. and the order is such that, of these indices that end up in the deque, the index at the front corresponds to the maximum, next index is the next maximum and so on.

   2. ```cpp
      while(!dq.empty() && arr[dq.back()] <= arr[i]) dq.pop_back();
      dq.push_back(i);
      ```

   3. these 2 lines help in the ordering, since the incoming element is pushed at the back, just because it trivially exceeds all of its right elements in the current window.

   4. since the elements corresponding to the indices at the back of the deque are the least, we eliminate all such indices, till we encounter an index whose corresponding element(in the main array) is greater than the incoming element, thus this makes the incoming element, the least among all the remaining elements in the queue.

   5. thus its index is added at the back.

3. Now, run a loop from k to end of the array.

4. the front element of the deque will always be the maximum index element for this current window(current window ends at element with index i). `ans.push_back(arr[dq.front()]);`

5. Remove those elements from the front of the queue if they are out of the current window. `while(!dq.empty() && dq.front() <= i-k) dq.pop_front();`

6. Insert the next element in the deque. 

   1. Before inserting the element, check if the element at the back of the queue is smaller than the current element , if it is so remove the element from the back of the deque, until all elements left in the deque are greater than the current element.  `while(!dq.empty() && arr[dq.back()] <= arr[i]) dq.pop_back();`
   2. Then insert the current element, at the back of the deque. `dq.push_back(i);`

7. since after adding the last element into the dequeu the loop stops, we need to write a separate line outside of the loop, to get the result of this last window and add it to our ending array. `ans.push_back(arr[dq.front()]);`

[Problem statement](https://www.geeksforgeeks.org/dsa/sliding-window-maximum-maximum-of-all-subarrays-of-size-k/)

---

## Minimum swaps for bracket balancing<a name="gfg-bracket-swaps"></a>

1. store positions of each  starting bracket '[' , initialise pos-pointer p=0.
2. iterate through the string, maintaining a count
   1. increment if '[' is encountered, decrement if ']' is encountered
   2. if count < 0, find the smallest p with pos[p] > i, i : index at which count < 0 was observed
   3. `ans += pos[p]-i`, since this `']'` and `'['` will be exchanged
   4. swap these characters
   5. reinitialize `count = 0` and carry out the remaining part of the string
3. [min-swaps.cpp](minimum_swaps_for_bracket_balancing.cpp)

[Problem statement](https://www.geeksforgeeks.org/dsa/minimum-swaps-bracket-balancing/)

---

## Count of permutations such that sum of K numbers from given range is even<a name="gfg-even-sum-permutations"></a>

1. Given a range **[low, high]**, both inclusive, and an integer **K**, the task is to select **K** numbers from the range(a number can be chosen multiple times) such that the sum of those **K** numbers is even. 
   Print the number of all such permutations.

2. **Input:** low = 4, high = 5, k = 3 
   **Output:** 4 
   **Explanation:** 
   There are 4 valid permutation. They are {4, 4, 4}, {4, 5, 5}, {5, 4, 5} and {5, 5, 4} which sum up to an even number.

   **Input:** low = 1, high = 10, k = 2 
   **Output:** 50 
   **Explanation:** 
   There are 50 valid permutations. They are {1, 1}, {1, 3}, .. {1, 9} {2, 2}, {2, 4}, …, {2, 10}, …, {10, 2}, {10, 4}, … {10, 10}. 
   These 50 permutations, each sum up to an even number.





### Solution

1. even-summed-permutations - either all numbers are even, or there are even number of odd numbers + some even numbers in this K-sized permutations

   1. odd-summed permutations - 
      1. if k is odd - all numbers odd, remove 2 odd numbers, replace with even, repeat this removal-replacement process
      2. if k is even - k-1odd + 1-even , k-3 odd + 3-even .....

2. firstly, find total number of even and odd numbers in the given range.

3. iterate k times to find number of ways of producing a permutation having even sum **and odd sum**

4. ```cpp
   int countEvenSum(int low, int high, int k)  {  
       int even_count = high / 2 - (low - 1) / 2;  
       int odd_count = (high + 1) / 2 - low / 2;  
       long even_sum = 1;  
       long odd_sum = 0;
       for(int i = 0; i < k; i++) {
           long prev_even = even_sum;  
           long prev_odd = odd_sum;
           even_sum = (prev_even * even_count) +  
                       (prev_odd * odd_count); 
           odd_sum = (prev_even * odd_count) + 
                      (prev_odd * even_count);  
       }
       cout << (even_sum);  
   }
   ```

5. 1st iteration - just checks how many ways of getting a permutation of size = 1 with even and odd sums

   1. basically check number of even numbers and odd numbers

6. 2nd iteration - permutations of size=2

   1. even+even, odd+odd = even summed permutations , which is going to be ![equation](https://latex.codecogs.com/gif.latex?%5Cbinom%7B%5Ctextrm%7Beven%5C_count%7D%7D%7B1%7D%5Ctimes%5Cbinom%7B%5Ctextrm%7Beven%5C_count%7D%7D%7B1%7D%20&plus;%20%5Cbinom%7B%5Ctextrm%7Bodd%5C_count%7D%7D%7B1%7D%5Ctimes%5Cbinom%7B%5Ctextrm%7Bodd%5C_count%7D%7D%7B1%7D)
   2. odd+even, even + odd = odd summed permutations, ![equation](https://latex.codecogs.com/gif.latex?%5Cbinom%7B%5Ctextrm%7Beven%5C_count%7D%7D%7B1%7D%5Ctimes%5Cbinom%7B%5Ctextrm%7Bodd%5C_count%7D%7D%7B1%7D%20&plus;%20%5Cbinom%7B%5Ctextrm%7Bodd%5C_count%7D%7D%7B1%7D%5Ctimes%5Cbinom%7B%5Ctextrm%7Beven%5C_count%7D%7D%7B1%7D)
   3. In case we are worried about **permutation order** , take a simple case of `[low=1,high=10]`,  even-summed permutation - 2,2 , 2,4 , 2,6  , 2,8 , 2,10,  4,2  4,4 ,  4,6  , 4,8 ..... hence we see that the cases for permutations with duplicate elements also gets counted in a correct way(no-double counting of permutations with duplicate element is occurring in our algorithm)

7. this is continued till K iterations , and since we want an even-summed permutation, the `even_sum` variable is returned.

[Problem statement](https://www.geeksforgeeks.org/dsa/count-of-permutations-such-that-sum-of-k-numbers-from-given-range-is-even/)

---

## Mirror Tree<a name="gfg-mirror-tree"></a>

1.  Mirror of a Binary Tree T is another Binary Tree M(T) with left and right children of all non-leaf nodes interchanged.
2. <img src="mirror_tree.gif" />





### Solution

1. [CODE](mirror_tree.cpp), [TEST](mirror_tree_tests.txt)
2. Call Mirror for left-subtree
3. Call Mirror for right-subtree
4. Swap left and right subtrees.
5. [geeksforgeeks practice](https://practice.geeksforgeeks.org/problems/mirror-tree/1)

[Problem statement](https://practice.geeksforgeeks.org/problems/mirror-tree/1)
