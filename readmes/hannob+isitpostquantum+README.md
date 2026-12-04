# isitpostquantum
Collecting information about cryptographic protocols and their post quantum support status

| Protocol | Status | Description |
| -- | -- | -- |
| TLS Key Exchange | Supported | Hybrid key exchanges (e.g., `mlkem768x25519`) are supported by current browsers and most TLS libraries, [RFC 10024](https://www.rfc-editor.org/info/rfc10024/) |
| TLS / WebPKI certificates | Not yet | Will likely be deployed as [Merkle Tree Certificates](https://datatracker.ietf.org/doc/draft-ietf-plants-merkle-tree-certs/) |
| Non-WebPKI X.509 certificates | Supported | Non-MTC X.509 certificates specified in [RFC 9881](https://www.rfc-editor.org/info/rfc9881/) |
| SSH key exchange | Supported | Hybrid key exchanges (e.g., `mlkem768x25519-sha256`) supported by modern OpenSSH (server/client), [RFC 10042](https://www.rfc-editor.org/info/rfc10042/) |
| SSH Host/Auth keys | Supported | Hybrid key type `ssh-mldsa44-ed25519` and signature algorithm supported by [OpenSSH 10.6](https://www.openssh.org/txt/release-10.6), [IETF draft](https://datatracker.ietf.org/doc/html/draft-miller-sshm-mldsa44-ed25519-composite-sigs-00) |
| DKIM | Not supported | to be filled ... |
| WebAuthn | Supported with caveats |  Protocol itself is agile; RPs can begin supporting, authenticator ecosystem is catching up quickly. ([social media thread](https://fosstodon.org/@iinuwa/117723272181477873)) |
| Wireguard | Not supported | Status: https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html (PSK is postquantum-secure by design) |
| DNSSEC | Not supported | But people are [working on it](https://wiki.ietf.org/en/group/pq-dnssec). |
| OpenVPN | Supported | Relies on TLS for public key crypto, hybrid key exchange and ML-DSA certs are supported in current versions: https://community.openvpn.net/PQCryptoOpenVPN |
