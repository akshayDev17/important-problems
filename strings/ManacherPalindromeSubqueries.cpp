/*
Manacher's Algorithm — O(n) build, O(1) palindrome substring query

Transform:
  Insert '#' between every character and at both ends: "abc" → "#a#b#c#"
  This unifies odd and even length palindromes — every palindrome in the
  transformed string is now odd-length.

Build p[]:
  p[i] = radius of the longest palindrome centered at index i in the
  transformed string (radius 0 means just the character itself).
  Maintain a "rightmost palindrome" window [2c-r, r] where c is its center
  and r = c + p[c] is the right boundary index (not radius).
  For each new i:
    1. If i >= r (outside or on boundary): expand from scratch, p[i] starts at 0.
    2. If i < r (inside window): mirror = 2*c - i, then two sub-cases:
       Case A — p[mirror] < r-i: mirror's palindrome is strictly inside the window,
         so by symmetry p[i] = p[mirror] exactly. The next expansion attempt is
         guaranteed to fail (same mismatch as mirror's boundary). Zero new comparisons.
       Case B — p[mirror] >= r-i: mirror's palindrome hits or exceeds the left boundary,
         so p[i] = r-i is all we can guarantee. Expansion starts at r+1 (first
         position outside the known window) — genuinely unknown territory.
    3. Update window: if i+p[i] > r, shift to c=i, r=i+p[i].

Query isPalindrome(l, r) on original string (0-indexed, inclusive):
  Map to transformed string: center = l + r + 1, required radius = r - l.
  Answer: p[center] >= required radius.
  Proof: a palindrome of length (r-l+1) in the original maps to radius (r-l)
  in the transformed string centered at position (l+r+1).
*/

#include<vector>
#include<iostream>
#include<string>

using namespace std;

class ManacherState{
  public:
    vector<int> p;
    ManacherState(string s){
      int l = s.length();
      this->p.assign(2*l+1, 0);
      BuildManacherArray(s);
    }
    bool isSubstringPalindrome(int l, int r) {return this->p[l+r+1] >= (r-l);}
  private:
    void BuildManacherArray(string s) {
      // this function builds the this->p array.
      int c=0, r=0;
      
      // string transformation
      string ts = "";
      for(int i = 0;i<s.length();i++) ts = ts + "#" + s[i];
      ts += "#";
      
      int n = ts.length();
      for(int i = 0;i<n;i++){
        // check within right-boundary
        if (i < r) {
          int mirror = 2*c - i;
          if (p[mirror] + i >= r) {
            // expand from j = r-i onwards
            int j = r-i;
            while(i - j >= 0 && i + j < n && ts[i-j] == ts[i+j]) j++;
            // j is at such a value where either:
            // 1. i -j < 0 ==> j needs to be reduced by 1
            // 2. i + j == n ==> j needs to be reduced by 1
            // 3. ts[i-j] != ts[i+j] ==> j needs to be reduced by 1
            j--;

            this->p[i] = j;
          } else this->p[i] = p[mirror];
        } else {
          // expand from scratch, within string bounds
          int j = 0;
          while(i - j >= 0 && i + j < n && ts[i-j] == ts[i+j]) j++;
          // j is at such a value where either:
          // 1. i -j < 0 ==> j needs to be reduced by 1
          // 2. i + j == n ==> j needs to be reduced by 1
          // 3. ts[i-j] != ts[i+j] ==> j needs to be reduced by 1
          j--;

          this->p[i] = j;
        }

        if (i + this->p[i] > r) {
          c = i;
          r = this->p[i] + i;
        }
      }
    }
};

int main() {
  int T; cin >> T;int t= 0; // no. of tests

  while(t < T){
    string s; cin >> s; // original string
    int Q; cin >> Q; // queries on the string
    cout << "\nResults for test = " << t+1 << endl;

    ManacherState *manacherS = new ManacherState(s);

    for(int q = 0;q<Q;q++){
      int l, r; cin >> l >> r;

      cout << "\t s[" << l << "..."  << r << "]\t==>\t" << s.substr(l, r-l+1) << "\t" << manacherS->isSubstringPalindrome(l, r) << endl;

    }

    t++;
  }
}
