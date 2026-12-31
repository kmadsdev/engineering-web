// The status of a payment, asked in two ways. Started by jump.py, which shows the machine code.
#include <cstdint>
enum class Status : uint8_t { CREATED = 1, PAID, FAILED, REFUNDED, EXPIRED, CHARGED_BACK };
extern "C" {
void b(), c(), d(), e(), f(), g();

int fee(Status s) {                 // each case only gives a number
    switch (s) {
        case Status::CREATED: return 11;
        case Status::PAID: return 25;
        case Status::FAILED: return 7;
        case Status::REFUNDED: return 40;
        case Status::EXPIRED: return 3;
        case Status::CHARGED_BACK: return 1500;
        default: return -1;
    }
}
int fee_all(Status s) {             // the same without default: another number runs off the end
    switch (s) {
        case Status::CREATED: return 11;
        case Status::PAID: return 25;
        case Status::FAILED: return 7;
        case Status::REFUNDED: return 40;
        case Status::EXPIRED: return 3;
        case Status::CHARGED_BACK: return 1500;
    }
}
void act(Status s) {                // each case does something else
    switch (s) {
        case Status::CREATED: return b();
        case Status::PAID: return c();
        case Status::FAILED: return d();
        case Status::REFUNDED: return e();
        case Status::EXPIRED: return f();
        case Status::CHARGED_BACK: return g();
    }
}
void act_if(Status s) {             // the same with if
    if (s == Status::CREATED) b();
    else if (s == Status::PAID) c();
    else if (s == Status::FAILED) d();
    else if (s == Status::REFUNDED) e();
    else if (s == Status::EXPIRED) f();
    else if (s == Status::CHARGED_BACK) g();
}
}
