// toy_bin.c
#include <stdio.h>
#include <string.h>

int main(void) {
    unsigned char buf[16];

    size_t n = fread(buf, 1, sizeof(buf), stdin);
    if (n < sizeof(buf)) {
        puts("FAIL");
        return 1;
    }

    if (memcmp(buf, "FLAG{TEST}", 10) == 0) {
        puts("SUCCESS");
    } else {
        puts("FAIL");
    }

    return 0;
}

