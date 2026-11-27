# Table of Contents

3. [Knuth-Morris-Pratt Algorithm for substring search](#kmp)
   1. [Solution](#sol3)
6. [Manacher's Algorithm — Palindrome Substring Queries](#manacher)
   1. [Algorithm](#manacher-algo)
   2. [Derivation](#manacher-derive)





String split in cpp:

```cpp
std::string s = "scott>=tiger>=mushroom";
std::string delimiter = ">=";

size_t pos = 0;
std::string token;
while ((pos = s.find(delimiter)) != std::string::npos) {
    token = s.substr(0, pos);
    std::cout << token << std::endl;
    s.erase(0, pos + delimiter.length());
}
std::cout << s << std::endl;
```



# Knuth-Morris-Pratt Algorithm<a name="kmp"></a>

1. used for pattern matching, or in better words, substring search.

2. find all occurrences of a string `pattern`  in a given string `s`

3. ```bash
   Input: pattern="bcgl", s="abcbcglx"
   output: true
   ```



## Solution<a name="sol3"></a>

1. **Naive solution** would be to iterate from `i=0 to i=len(s)-len(pattern)` and check for all appropriate matches, `O(len(s)*len(pattern))` approach

2. iterate through the string `pattern` and construct an auxiliary array called `lps[]`, that stores the **length of longest proper prefix, which is also a suffix**, of the pattern

   1. at each position `i`  in the pattern, `lps[i]` indicates the **longest proper prefix** for the substring `pattern[0:i+1]`, i.e. indices 0 to i in pattern.

   2. longest proper prefix is defined as the longest prefix of a given string, and **not the entire string**.

   3. Here, we are trying to find the longest proper prefix, which is also a  **suffix** (or else, trivially the longest proper prefix would have been `pattern[0...m-2]`) .

   4. in our case, the array **`lps[]`** actually stores the longest proper prefix of the pattern, which is also a suffix.

      1. thus if `pattern="abcaby"`, then `abcab` is the longest proper prefix of this string.

   5. Reference code(also present as a section in [kmp.cpp](kmp.cpp))

      ```cpp
      // construct lpp
      int i = 0, j = 0;
      while(j < m){
          if(p[i] == p[j]){
              if(i == j) lpp[i] = 0;
              else{
                  lpp[j] = lpp[j-1]+1;
                  i++;
              }
          }
          else{
              if(i == 0) lpp[j] = 0;
              else{
                  while(i > 0 && p[j] != p[i]) i = lpp[i-1];
                  if(p[i] == p[j]) lpp[j] = lpp[i]+1;
                  else lpp[j] = 0;
              }
          }
          j++;
      }
      ```

   6. the `i` and `j` pointers serve as storing the length of the longest proper prefix which is also a suffix

      1. if `p[i] == p[j]` and `i != j` and this is the first time that this is occurring, we know that we have found a prefix, which is also a suffix, for the string `p[i....j]`(both indices included).
      2. hence we perform `i++;j++;` on such a discovery, and also `lpp[j] = lpp[j-1] `, since we have found a string which is a prefix and a suffix of the substring `p[0....j]` since we now want to check whether for the substring `p[i+1....j+1]` is `p[i+1] ==  p[j+1]`, i.e. for the substring `p[0.....j+1]` does `p[i]+[i+1] == p[j]+p[j+1]` (string concatenation), i.e. can we find a prefix which is also a suffix longer than that found in step-1 .
         1. we also perform `lpp[j] = lpp[j-1]` in case `p[i] == p[j] && i != j` because this indicates an existence of an even longer prefix(which is also a suffix) than that indicated by `lpp[j-1]`(remember the definition of **`lpp`**), for the substring `p[0....j]` .
      3. if yes, we further increment i and j in hopes of finding the lpp which is also a suffix, of length 3 and so on and so forth.
      4. if no, i.e. we found that `p[i] != p[j]`(incremented i and j), we  suspect that we might have encountered some other kind of prefix(which is also a suffix) having some common characters (i, i+1.. i' , j, j+1, ....j' such that p[i'] != p[j'], but p[i] == p[j], p[i+1]==p[j+1].... ) and since this may not be the longest prefix found yet, we iterate `i` back to `lpp[i-1]` which stores the information about the last time(starting index of such a prefix) such a prefix `p[i,i+1...i']` was encountered.
      5. for instance, `pattern = "AAACAAAA"`, the corresponding `lps[] = [0 1 2 0 1 2 3 3]`, notice at points `i=0, j = 4` both i and j continuously increment, till `i=3, j = 7`, at which point the code `j = lps[j-1]` is executed, which basically means that 

3. **searching**

   1. re-initialise `i=0;j=0;` , let `n` be the length of the string to be searched in.
   2. while `p[j]==s[i]` increment both i and j.
      1. if j reaches its limit, i.e. end of string, append the position of i at which the first match was found, in other words, append `i-j` to an answer list.
      2. if doesn't reach its limit, it means not all characters of the pattern matched the current substring `s[i-j...i]`, but the string `s[i-j....i-1]` matched completely with `p[0...j-1]` meaning that we **don't need to check for **, since we know by the definition of **`lps[]`** that `lps[j-1]` is count of characters of `p[0…j-1]` that are both proper prefix and suffix.
      3. `if(j == m){ans.pb(i-j);j=lpp[j-1];}` this line tells us that since the first lpp[0...j-1] characters matched, and that `j = lpp[j-1]` gives us the next character that we need to check for mismatch.







# Manacher's Algorithm — Palindrome Substring Queries<a name="manacher"></a>

- Complexity: **O(n) build**, **O(1) per palindrome query**
- [ManacherPalindromeSubqueries.cpp](ManacherPalindromeSubqueries.cpp)

## Algorithm<a name="manacher-algo"></a>

- **Transform** the original string by inserting `#` between every character and at both ends
  - e.g. `"abc"` → `"#a#b#c#"`
  - unifies odd and even length palindromes — every palindrome in the transformed string is now odd-length

- **Build `p[]`** where `p[i]` = radius of the longest palindrome centered at index `i` in the transformed string
  - maintain a *rightmost palindrome window* `[2c-r, r]` where `c` is its center and `r = c + p[c]` is the right boundary index (not radius)
    - at i = 0, c = 0, r = 0.
  - for each new index `i`:
    1. **Outside window** (`i >= r`): expand from scratch, `p[i]` starts at 0
    2. **Inside window** (`i < r`): `mirror = 2*c - i`, then two sub-cases:
       - **Case A** — `p[mirror] < r-i`: mirror's palindrome is strictly inside the window → `p[i] = p[mirror]` exactly, expansion fails immediately (zero new comparisons)
       - **Case B** — `p[mirror] >= r-i`: mirror's palindrome hits/exceeds the left boundary → `p[i] = r-i`, expansion starts fresh at `r+1`; each match increments `p[i]` and pushes `r` right by 1, first mismatch stops
    3. **Update window**: if `i + p[i] > r`, shift to `c = i`, `r = i + p[i]`

- **Query** `isPalindrome(l, r)` on the original string (0-indexed, inclusive):
  - map to transformed string: `center = l + r + 1`, `required_radius = r - l`
  - answer: `p[center] >= required_radius`
  - a palindrome of length `(r-l+1)` in the original maps to radius `(r-l)` in the transformed string centered at `(l+r+1)`

## Derivation<a name="manacher-derive"></a>

**Why the `#` transform:**
- To expand from a character, the string must be odd-length so every center is an integer index
- But even an odd-length input can contain even-length palindromic substrings (e.g. `"aab"` contains `"aa"`), which have no integer center in the original string
- Inserting `#` between every character and at both ends creates a center (`#`) for every gap, making all palindromes odd-length in the transformed string regardless of input
- for even lengthed strings: `l = 2k, no. of hashes = 2k + 1 , length of new strings = 4k + 1 = odd`
   - for odd lengthed strings: `l = 2k+1, no. of hashes = 2k + 1 + 1 = 2(k+1) , length of new strings = 4k + 3 = 2(2k+1) + 1 = odd`

**Why store radius instead of length:**
- A palindrome of length `L` centered at `i` has radius `(L-1)/2`; storing radius avoids the `/2` at every step and makes the boundary check `i + p[i] > r` natural

**Why `c` and `r`:**
- Expanding from scratch at every `i` is O(n²)
- If a long palindrome centered at `c` covers indices `[2c-r, r]`, then for any `i < r` inside it, the substring at `i` mirrors the substring at `2c - i` (derived as: mirror is `i - 2(i-c) = 2c - i`)
- We persist `c` (center) and `r` (right boundary = `c + p[c]`) to reuse this

**Why the two sub-cases when `i < r`:**
- `p[2c-i] < r-i`: mirror's palindrome is strictly inside the window → by symmetry p[i] = p[2c-i] exactly, no expansion needed
- `p[2c-i] >= r-i`: mirror's palindrome hits/exceeds the left boundary → we can only guarantee `p[i] = r-i`; expand from `r+1` to discover new structure

**Deriving the query formula:**
- Original index `l` maps to transformed index `2l+1` (l characters + l+1 `#`s up to and including `s[l]`)
- So `l' = 2l+1`, `r' = 2r+1`
- Center of `[l', r']` in transformed = `(2l+1 + 2r+1) / 2 = l+r+1`
- Check: right boundary of palindrome at center must reach at least `r'`, i.e. `(l+r+1) + p[l+r+1] >= 2r+1`, which simplifies to `p[l+r+1] >= r-l`
