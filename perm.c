// What Android's netd keeps for apps without INTERNET: uid -> permissions. 0: socket() is refused, as with GrapheneOS's Network permission off.
#include <linux/bpf.h>
#include <sys/syscall.h>
#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int c, char **v) { // perm MAP UID deny|allow|show
  union bpf_attr a; memset(&a, 0, sizeof a); a.pathname = (uint64_t)(uintptr_t)v[1];
  int fd = syscall(SYS_bpf, BPF_OBJ_GET, &a, sizeof a); if (fd < 0) { perror("get"); return 1; }
  uint32_t k = atoi(v[2]); uint8_t p = 0; memset(&a, 0, sizeof a); a.map_fd = fd; a.key = (uint64_t)(uintptr_t)&k; a.value = (uint64_t)(uintptr_t)&p;
  long r = 0;
  if (!strcmp(v[3], "deny")) { a.flags = BPF_ANY; r = syscall(SYS_bpf, BPF_MAP_UPDATE_ELEM, &a, sizeof a); }
  if (!strcmp(v[3], "allow")) { union bpf_attr d; memset(&d, 0, sizeof d); d.map_fd = fd; d.key = (uint64_t)(uintptr_t)&k; r = syscall(SYS_bpf, BPF_MAP_DELETE_ELEM, &d, sizeof d); }
  if (r) perror(v[3]);
  a.flags = 0; r = syscall(SYS_bpf, BPF_MAP_LOOKUP_ELEM, &a, sizeof a); printf("uid %u: %s\n", k, r ? "not listed (allowed)" : p & 4 ? "allowed" : "DENIED"); return 0;
}
