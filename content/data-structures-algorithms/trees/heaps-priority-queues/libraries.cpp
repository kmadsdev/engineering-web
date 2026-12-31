#include <cstdio>
#include <functional>
#include <queue>
#include <vector>

int main() {
    std::vector<int> x = {30, 10, 40, 20};
    std::priority_queue<int> plain(x.begin(), x.end());
    printf("priority_queue<int>, on top: %d\n", plain.top());
    std::priority_queue<int, std::vector<int>, std::greater<int>> small(x.begin(), x.end());
    printf("with std::greater, on top: %d\n", small.top());
    struct Job { int rank; char name; };
    auto later = [](const Job& a, const Job& b) { return a.rank > b.rank; };
    std::priority_queue<Job, std::vector<Job>, decltype(later)> same(later);
    for (char name : {'A', 'B', 'C'}) same.push({5, name});
    printf("same rank:");
    for (; !same.empty(); same.pop()) printf(" %c", same.top().name);
    printf("\n");
}
