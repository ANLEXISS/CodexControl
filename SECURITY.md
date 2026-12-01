# Security policy

The current prototype performs no shell, network or filesystem operations.
Report vulnerabilities privately through a GitHub security advisory when
available and use only synthetic reproduction data.

Future execution adapters must be treated as untrusted-input boundaries. A
coding model must never grant itself permissions, alter retry limits or declare
its own unverified output successful.
