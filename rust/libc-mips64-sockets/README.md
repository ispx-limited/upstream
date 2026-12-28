---
title: Sockets do not work on mips64 with Rust 1.101
project: Rust
component: libc
status: fixed elsewhere
found: 2026-12-28
affects: libc 0.2.191, in Rust 1.101.0 and the nightly of 2026-12-27
reproduced: 2026-12-28
checked: 2026-12-28
ai_model: claude-opus-5-6
ai_tool: Claude Code 2.1.358
upstream_url: https://github.com/rust-lang/libc/pull/5651
submitted:
decided: 2026-10-20
fixed_in: libc 0.2.192
reason: The libc project had found and fixed it before we did. Rust itself does not have that version yet.
---

# Sockets do not work on mips64 with Rust 1.101

## Symptom

On 64-bit MIPS Linux with glibc, a program built with Rust 1.101 cannot set an option on a
socket:

```
Os { code: 99, kind: Uncategorized, message: "Protocol not available" }
```

A `UdpSocket` is made as a TCP socket. In our case a DHCP client stopped as soon as it
started, on a Ubiquiti UniFi Security Gateway.

## Cause

MIPS has its own numbers for sockets. `libc` chooses them by the architecture. In 0.2.191
the list in `src/new/linux_uapi/asm/mod.rs` names `mips` and `mips32r6` twice, where the
second pair should be `mips64` and `mips64r6`. So mips64 gets the numbers that other
architectures use: 1 and 6 for `SOL_SOCKET` and `SO_BROADCAST`, and not 65535 and 32.

The same mistake is in the lists for glibc, for the types of socket, which is why UDP turns
into TCP, and for signals, `sigaction` and mutexes. We have only seen the sockets fail.

Rust 1.100 has libc 0.2.189, from before that file, and is not affected.

## Evidence

The same program and compiler, with only the version of libc in the standard library
changed. Traced with `qemu-mips64 -strace` on 2026-12-28:

```
rustc 1.101.0 (4fe83d837 2026-12-22)
version = "0.2.191"
1542 socket(PF_INET,SOCK_STREAM|SOCK_CLOEXEC,IPPROTO_IP) = 3
1542 setsockopt(3,1,6,0x74a81a636924,0x4) = -1 errno=99 (Protocol not available)
1542 write(1,0x12016d7e0,77)Err(Os { code: 99, kind: Uncategorized, message: "Protocol not available" })
version = "0.2.192"
1725 socket(PF_INET,SOCK_DGRAM|SOCK_CLOEXEC,IPPROTO_IP) = 3
1725 setsockopt(3,65535,32,0x70a5e8974924,0x4) = 0
1725 write(1,0x12016d7e0,7)Ok(())
```

Rust 1.100.1, with nothing changed:

```
version = "0.2.189"
1519 socket(PF_INET,SOCK_DGRAM|SOCK_CLOEXEC,IPPROTO_IP) = 3
1519 setsockopt(3,65535,32,0x7ac267bfb944,0x4) = 0
1519 write(1,0x12016d7e0,7)Ok(())
```

## Reproduce

1. Start a container: `docker run --rm -it rust:1.100-slim-trixie bash`
2. Install what is needed:

   ```
   apt-get update && apt-get install -y curl gcc-mips64-linux-gnuabi64 libc6-dev-mips64-cross qemu-user
   rustup toolchain install 1.101 --profile minimal -c rust-src
   export RUSTUP_TOOLCHAIN=1.101 RUSTC_BOOTSTRAP=1
   export CARGO_TARGET_MIPS64_UNKNOWN_LINUX_GNUABI64_LINKER=mips64-linux-gnuabi64-gcc
   export CARGO_TARGET_MIPS64_UNKNOWN_LINUX_GNUABI64_RUSTFLAGS="-C target-feature=+crt-static"
   ```

3. Make a program with `cargo new /p --vcs none && cd /p` and put this in `src/main.rs`:

   ```rust
   fn main() {
       let socket = std::net::UdpSocket::bind("0.0.0.0:0").unwrap();
       println!("{:?}", socket.set_broadcast(true));
   }
   ```

4. Build and trace it. The option fails:

   ```
   cargo build --release -Zbuild-std=std,panic_abort --target mips64-unknown-linux-gnuabi64
   qemu-mips64 -strace target/mips64-unknown-linux-gnuabi64/release/p 2>&1 | grep sock
   ```

5. In `$(rustc --print sysroot)/lib/rustlib/src/rust/library/Cargo.lock`, change the
   version of `libc` to 0.2.192 and its checksum to
   `8cccbe505377e09edd634cc071be482879f2a2c6e8503a71693da34dba924308`.
6. Repeat step 4. It prints `Ok(())`.

## Fix

Use libc 0.2.192 in the standard library, as in step 5. This only helps a build that makes
its own standard library, which every build for this target does. For a program that uses
`libc` itself, `cargo update -p libc` is enough.

Rust's own update to that version is open:
[rust-lang/rust 168029](https://github.com/rust-lang/rust/pull/168029). On 2026-12-28 its
stable, beta and main branches all still name 0.2.191.

## Tested

A UniFi Security Gateway (Cavium CN5020, big-endian). Before, the DHCP client stopped at
once. After, it got an address, and SSH and an MQTT client worked. Only the glibc target
was tried, not musl.

## Sources

- The fix, which names the same typing error:
  <https://github.com/rust-lang/libc/pull/5651>
- The list as it was, in 0.2.191:
  <https://github.com/rust-lang/libc/blob/0.2.191/src/new/linux_uapi/asm/mod.rs>

## AI use

- claude-opus-5-6, in Claude Code 2.1.358: traced the failure, found the fix that existed,
  ran the comparison and wrote this record.
- The fix is the work of the libc project.
- A person directed the work and owns the result.

## History

- 2026-10-20: fixed in libc by chenx97.
- 2026-12-20: libc 0.2.192 released.
- 2026-12-28: found by us on a real router, then traced to this.
