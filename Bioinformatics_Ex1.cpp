#include <iostream>
#include <string>
#include <set>
using namespace std;

int main() {
    string S = "ATTGCCCCGAAT";
    set<char> alphabet;  

    for (char c : S) {
        alphabet.insert(c);
    }

    cout << "The alphabet of the sequence is: ";
    for (char c : alphabet) {
        cout << c << " ";
    }
    cout << endl;

    return 0;
}