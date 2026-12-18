// Problem: Minimum Time to Complete All Tasks
// Platform: LeetCode
// Difficulty: Hard
// URL: https://leetcode.com/problems/minimum-time-to-complete-all-tasks/
// Runtime: 2 s | Memory: 20.20MB
// Solved on: 2026-12-18
static bool compare(vector<int> &v1, vector<int> &v2){
    if(v1[1] < v2[1]) return true;
    else if(v1[1] == v2[1]) return v1[0] >= v2[0];
    else return false;
}

int findMinimumTime(vector<vector<int>>& t) {
    int n = t.size();
    sort(t.begin(), t.end(), compare);

    // for(auto v : t){
    //     cout << v[0] << v[1] << v[2] << "\n";
    // }

    vector<int> slots(2002, 0); 

    for(auto v : t){

        int s = v[0];
        int e = v[1];
        int d = v[2];

        for(int i = e; i >= s; i--){
            if(slots[i] == 1) d--;
        }


        while(d > 0){

            if(slots[e] == 0){
                slots[e] = 1;
                d--;
            }

            e--;
        }
        
    }


    int ans = 0;
    for(auto val : slots){
        //cout << val << " ";
        if(val == 1) ++ans;
    }

    return ans; 
}