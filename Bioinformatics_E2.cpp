#include <iostream>
#include <vector>
#include <string>

using namespace std;

int main() {
    string seq = "ATTGCCCCGAAT";
    vector<char> alph;
    vector<int> freq;

    for (char ch : seq) {
        bool found = false;
        int index = 0;

        for (int i = 0; i < alph.size(); i++) {
            if (alph[i] == ch) {
                found = true;
                index = i;
                break;
            }
        }

        if (!found) {
            alph.push_back(ch);
            freq.push_back(1);
        } else {
            freq[index]++;
        }
    }

    for (char ch : alph) {
        cout << ch << " ";
    }
    cout << endl;

    for (int count : freq) {
        double rel_freq = (double)count / seq.length();
        cout << rel_freq << endl;  
    }

    return 0;
}