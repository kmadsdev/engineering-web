// How many bytes a status takes in C++, and which numbers fit into it. Started by bytes.py and borders.py.
#include <cstdint>
#include <cstdio>
#include <initializer_list>
enum Flag { GREEN = 1, YELLOW, RED };                                       // the old kind: no size given
enum class Wide { CREATED = 1, PAID };                                      // the new kind: an int
enum class Status : uint8_t { CREATED = 1, PAID, FAILED, REFUNDED, EXPIRED, CHARGED_BACK };   // one byte
struct Payment { int64_t id; int32_t cents; Status status; };

const char *text(Status s) {
    switch (s) {
        case Status::CREATED: return "created";
        case Status::PAID: return "paid";
        case Status::FAILED: return "failed";
        case Status::REFUNDED: return "refunded";
        case Status::EXPIRED: return "expired";
        case Status::CHARGED_BACK: return "charged back";
    }
    return "(no name)";
}
int main(int argc, char **) {
    if (argc > 1) {
        for (int number : {6, 7, 200, 262}) {
            Status s = static_cast<Status>(number);
            printf("%3d in the C++ type: %3d, %s\n", number, static_cast<int>(s), text(s));
        }
        return 0;
    }
    printf("enum Flag                    %zu bytes\nenum class Wide              %zu bytes\nenum class Status : uint8_t  %zu byte\n", sizeof(Flag), sizeof(Wide), sizeof(Status));
    Payment p{7001, 9000, Status::CHARGED_BACK};
    printf("a payment in C++            ");
    for (int i = 0; i < 13; i++) printf("%s%02x", i == 8 || i == 12 ? "  " : " ", reinterpret_cast<unsigned char *>(&p)[i]);
    printf("  + %zu empty bytes\n", sizeof p - 13);
}
