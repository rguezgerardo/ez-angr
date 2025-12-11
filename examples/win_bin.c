#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win(void) {
    puts("WIN!");
    exit(0);
}

void lose(void) {
    puts("LOSE :(");
    exit(0);
}

int main(void) {
    char buf[16];

    if (!fgets(buf, sizeof(buf), stdin)) {
        lose();
    }

    char *p = strchr(buf, '\n');
    if (p) *p = '\0';

    if (strcmp(buf, "opensesame") == 0) {
        win();
    } else {
        lose();
    }

    return 0;
}
