# Security Policy

## Supported versions

| Version | Security support |
|---|---|
| 1.x | Supported for five years from the release date of 1.0.0 |
| Earlier than 1.0 | Unsupported |

## Reporting a vulnerability

Please report security issues privately through **Security and quality → Advisories → Report a vulnerability**.

[Submit a private vulnerability report](https://github.com/onalsaid/reportaudit-lab/security/advisories/new)

Include the affected version, a description of the issue, the observed impact, and any suggested fix. Remove credentials and personal information from screenshots and logs.

## What to expect

- We aim to acknowledge reports within **3 business days**.
- We aim to provide an initial assessment within **10 business days**.
- We aim to coordinate a fix and disclosure within **90 days**. We will credit the reporter unless they prefer otherwise.

## Good-faith research

Keep testing within systems you own or have permission to test. Avoid accessing other people's data or disrupting services. Give maintainers a reasonable opportunity to investigate and fix the issue before disclosure.

## Verifying releases

Starting with version 1.0.0, releases are intended to include a CycloneDX SBOM, SHA-256 checksums, and signed provenance. After downloading the release archive and its checksums, run:

```bash
sha256sum -c SHA256SUMS
gh attestation verify reportaudit-1.0.0.tar.gz --repo onalsaid/reportaudit-lab
```