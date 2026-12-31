// Bytes per entry of std::unordered_map. c++ -std=c++20 -O2 -o mem mem.cpp && ./mem
#include <cstdint>
#include <cstdio>
#include <malloc/malloc.h>
#include <unordered_map>
int main() {
  malloc_statistics_t a, b;
  malloc_zone_statistics(nullptr, &a);
  std::unordered_map<uint64_t, uint64_t> m;
  for (uint64_t i = 0; i < 1000000; i++) m[(i + 1) * 0x9E3779B97F4A7C15u] = i;
  malloc_zone_statistics(nullptr, &b);
  printf("std::unordered_map: %.1f bytes per entry, %zu buckets, max_load_factor %.1f\n",
         (double)(b.size_in_use - a.size_in_use) / m.size(), m.bucket_count(), m.max_load_factor());
}
