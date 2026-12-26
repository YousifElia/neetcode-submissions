class Solution {
    int[][] cache;
    String s;
    public int longestPalindromeSubseq(String s) {
        this.cache = new int[s.length() + 1][s.length() + 1];
        this.s = s;
        for(int[] c : cache) Arrays.fill(c, -1);

        return dp(0, s.length() - 1);
    }

    private int dp(int i, int j){
        if(i > j) return 0;
        if(i == j) return 1;
        if(cache[i][j] != -1) return cache[i][j];

        if(s.charAt(i) == s.charAt(j)) return cache[i][j] = 2 + dp(i + 1, j - 1);
        else return cache[i][j] = Math.max(dp(i + 1, j), dp(i, j - 1));
    }
}