// Problem: #691 - Stickers to Spell Word
// Platform: LeetCode
// Difficulty: Hard
// URL: https://leetcode.com/problems/stickers-to-spell-word/
// Runtime: 15
	s | Memory: 19.24MB
// Solved on: 2026-12-03
    // take;
    string s=stickers[i];
    vector<char>pop_ele;
    for(auto it:s){

        if(mp.find(it)!=mp.end()){
            mp[it]--;
        if(mp[it]==0) mp.erase(it);
        pop_ele.push_back(it);
        }
    }
   int take=1+ solun(mp,stickers,0);
    for(auto it:pop_ele) mp[it]++;
    
    // Not take

    int notake=solun(mp,stickers,i+1);
    return min(take,notake);
}
int minStickers(vector<string>& stickers, string target) {
    unordered_map<char,int>mp;
    int n=stickers.size();

    for(auto it:target) mp[it]++;
    return solun(mp,stickers,0);
}