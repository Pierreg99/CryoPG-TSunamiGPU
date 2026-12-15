#include "probe.h"
#include <stdio.h>
int main(void) { char out[32768]; int r=cryo_probe(out,sizeof out); fputs(out,stdout); return r; }
