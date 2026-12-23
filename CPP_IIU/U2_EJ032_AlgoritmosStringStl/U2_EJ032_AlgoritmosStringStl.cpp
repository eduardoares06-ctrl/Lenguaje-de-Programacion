#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string s_txt = "banana";

    cout << count(s_txt.begin(), s_txt.end(), 'a') << endl;
    // 3

    reverse(s_txt.begin(), s_txt.end());
    cout << s_txt << endl;
    // "ananab"

    transform(s_txt.begin(), s_txt.end(), s_txt.begin(), ::toupper);
    cout << s_txt << endl;
    // "ANANAB"

    sort(s_txt.begin(), s_txt.end());
    cout << s_txt << endl;
    // "AAABNN"

    return 0;
}
