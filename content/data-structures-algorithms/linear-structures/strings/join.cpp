// Joins n parts of 10 letters in two ways, the smallest of 5 runs in ms. Started by joining.py
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <string>
static volatile size_t sink;
static void plus(std::string &s, const std::string &part) { s = s + part; }          // builds a new string, then replaces the old one
static void append(std::string &s, const std::string &part) { s += part; }           // uses the spare room
int main(int n, char **a) {
    const std::string part = "Zoe & Finn";
    const char *names[] = {"C++ s = s + part", "C++ s += part"};
    void (*ways[])(std::string &, const std::string &) = {plus, append};
    for (int w = 0; w < 2; w++) {
        printf("%s", names[w]);
        for (int i = 1; i < n; i++) {
            double best = 1e9;
            for (int run = 0; run < 5; run++) {
                auto t = std::chrono::steady_clock::now();
                std::string s;
                for (int k = 0; k < atoi(a[i]); k++) ways[w](s, part);
                sink = s.size();
                double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
                if (ms < best) best = ms;
            }
            printf(",%.3f", best);
        }
        printf("\n");
    }
}
