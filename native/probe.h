#ifndef CRYO_PROBE_H
#define CRYO_PROBE_H
#include <stddef.h>
/* Writes a bounded human-readable report. 0 = at least one device completed a queue smoke test. */
int cryo_probe(char *out, size_t capacity);
typedef int (*cryo_cancel_fn)(void *context);
/* Cooperative cancellation between driver calls, not cancellation of a blocked Vulkan call. */
int cryo_probe_cancel(char *out, size_t capacity, cryo_cancel_fn cancel, void *context);
#endif
