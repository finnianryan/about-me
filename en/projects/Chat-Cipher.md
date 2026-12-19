
An encryption program

---

### Project Overview

**chat-cipher** is a **local, zero-storage, offline end-to-end cipher compiler** available as both a **single-file offline HTML web app** and a **Node.js CLI**. It encrypts arbitrary UTF-8 text (including multilingual characters, symbols, and Emoji) and encodes it into **pure ASCII letters (`A-Za-z`)**, allowing lossless transmission over SMS, messaging apps, email, or any plain-text channel without triggering link detection, special-character escaping, or encoding truncation.

Github : https://github.com/finnianryan/chat-cipher

---

### How It Works

The encryption pipeline follows the **Encrypt-then-MAC** paradigm, built directly on the native **Web Crypto API** (with zero third-party cryptographic dependencies). It defaults to **Protocol v2** while remaining backward-compatible with v1.

#### 1. Recipient-Bound Key Derivation (KDF)
Both parties provide a matching **Recipient** name and a **Passphrase or Random Key**. The recipient name is normalized first (stripping invisible zero-width / BiDi control characters from mobile copy/paste and applying Unicode NFC normalization):
- **Passphrase Mode**: Uses `chat-cipher-recipient-kdf-v2:<recipient>` as the salt and runs **PBKDF2-HMAC-SHA512 (310,000 iterations)** to derive a 256-bit recipient-specific master key. Even if different contacts share the same passphrase, their derived keys are completely isolated, preventing cross-recipient rainbow-table attacks.
- **One-Time Random Key Mode**: Generates a 256-bit random master key, appends a **2-byte SHA-256 checksum** (34 bytes total), and encodes it in Base52 to immediately detect copy/paste typos. The key is then bound to the recipient name via **HKDF-SHA256**. On decryption, valid random keys are recognized automatically and bypass PBKDF2 for millisecond-level decryption.

#### 2. Two-Level Dynamic Subkey Isolation (Per-Message Keys)
The master key is never used directly to encrypt messages. Instead, isolated subkeys are derived via two-level **HKDF-SHA256**:
1. **Level 1 (Epoch Rolling Key)**: `MasterKey + Epoch (default 1-hour window) -> EpochKey`
2. **Level 2 (Per-Message Subkeys)**: `EpochKey + random 12-byte Nonce -> (K_enc, K_mac, KeyTag)`
   - `K_enc`: 256-bit **AES-CTR** encryption key
   - `K_mac`: 256-bit **HMAC-SHA256** authentication key
   - `KeyTag`: 4-byte key fingerprint used to distinguish key/recipient mismatches from tampered ciphertexts, and to support automatic multi-contact keyring matching

Because every message uses a fresh random `Nonce`, encrypting the exact same plaintext twice produces completely different ciphertexts.

#### 3. Payload Hiding, Encryption & Authentication (Protocol v2)
- **Payload Framing & Length Hiding**: An optional 4-byte expiration timestamp (`ExpireAt`) is prepended to the UTF-8 plaintext and padded with **16-byte PKCS#7 padding**. This masks the exact length of short messages (mitigating length-analysis attacks) and keeps the TTL encrypted inside the payload rather than exposed in plaintext.
- **Symmetric Encryption**: Encrypts the padded payload using **AES-256-CTR** (12-byte `Nonce` + 4-byte big-endian block counter).
- **Independent Authentication**: Computes **HMAC-SHA256** over `Header + Ciphertext` and truncates it to a 16-byte (128-bit) MAC tag. Decryption strictly verifies the MAC in constant time before decrypting and enforcing TTL expiration.

Complete v2 binary packet layout (minimum 53 bytes):
```text
[ Header (21 B) ]                                  [ Ciphertext (16n B) ]  [ MAC (16 B) ]
├─ VersionFlags (1 B): high 4 bits = version, low 4 bits = TTL flag
├─ Epoch        (4 B): time-window index
├─ Nonce       (12 B): per-message random nonce
└─ KeyTag       (4 B): key-matching fingerprint
```

#### 4. Pure-Letter Base52 Encoding
The binary packet is converted into pure `A-Za-z` characters via exact chunked `BigInt` base conversion (chunked by `52^9` for fast processing of large inputs):
- Leading `0x00` bytes map to leading `'A'` characters, ensuring a 100% lossless bijection between bytes and ASCII letters.
- Decoding automatically ignores all whitespace and line breaks, making it resilient to SMS wrapping and 5-character grouped formatting.

#### 5. Offline & Zero-Storage Security Design
- **Single-File Distribution**: `esbuild` bundles the core cryptography, UI logic, and styles into a single self-contained HTML file (~45 KB) that runs offline with a double-click and can be shared directly with recipients.
- **Strict Isolation & Memory Zeroization**: A strict Content Security Policy (`default-src 'none'; connect-src 'none'`) blocks all network requests at the browser level. Everything stays strictly in memory—nothing is written to `localStorage`, cookies, or disk—and sensitive byte buffers are actively overwritten with zeros (`zeroize`) after use.