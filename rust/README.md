# Rust

<https://github.com/rust-lang>

The compiler, its standard library, and the `libc` crate that the library uses for the
numbers and types of each system.

## Sending a change

By pull request on GitHub: `rust-lang/libc` for a constant or a type of a system,
`rust-lang/rust` for the compiler and the standard library. Rust has
[a policy on LLMs](https://forge.rust-lang.org/policies/llm-usage.html). Read it before
sending anything made with one.

## Applying a patch from here

Nothing here is a patch yet. The record says how to use the version that has the fix.

## Fixes

<!-- index start -->
| Fix | Component | Status | Last checked | AI model | Upstream |
|---|---|---|---|---|---|
| [Sockets do not work on mips64 with Rust 1.101](libc-mips64-sockets/README.md) | libc | fixed elsewhere | 2026-12-28 | claude-opus-5-6 | [link](https://github.com/rust-lang/libc/pull/5651) |
<!-- index end -->
