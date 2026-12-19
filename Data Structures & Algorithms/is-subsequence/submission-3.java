class Solution {
    public boolean isSubsequence(String s, String t) {
        int j = 0;

        char[] stringS = s.toCharArray(); 
        char[] stringT = t.toCharArray(); 

        for(int i = 0; i < t.length() && j < s.length(); i++) {
            if(stringS[j] == stringT[i]) {
                j++;
            }
        }
        return j == s.length();
    }
}