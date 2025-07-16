
# EnvKeyring

A tiny CLI for managing per-project environment secrets locally.

- Stores entries in an encrypted file per project
- CRUD for keys with namespacing
- Simple TOTP helper for API tokens that rotate
- Zero external dependencies; pure Python

Roadmap
- Basic file backend (v0)
- CLI with subcommands (v0)
- Optional keyring integration (later)
- Tests and docs

Usage

- `envkey set app api_key abc123`
- `envkey get app api_key`
- `envkey ls`

TOTP
Use `envkeyring.totp.totp(secret)` to generate a code.

Notes
- Data is base64-encoded only in v0.
- Consider real encryption for v1.
