I can't reliably recall the individual findings from the Ada Logics audit of Notation in 2023. I don't have trustworthy details on its titles, severity ratings, or affected components, and listing seven items would risk presenting guesses as the report's contents.

To get the actual findings, you could check:
- The Notary Project website (notaryproject.dev) and its security or audit documentation
- The `notaryproject/notation` GitHub repository, which may host audit reports or links to them
- CNCF project security pages, since Notary Project work is under CNCF

If you're interested in the kinds of issues a security audit of an artifact-signing tool would typically examine, these are reasonable areas to review, though they are not claims about the Ada Logics report:
1. **Signature verification logic**: whether trust policies and certificate chain validation can be bypassed or misapplied.
2. **Key and credential handling**: storage, permissions, and exposure of private keys or plugin credentials.
3. **Plugin and extension interfaces**: how external signing plugins are invoked, authenticated, and isolated.
4. **Input parsing**: handling of malformed signature envelopes, manifests, or OCI artifacts.
5. **Registry interaction**: integrity of artifact references and protection against tag or digest substitution.
6. **Timestamp and revocation checks**: correctness of time validation and certificate revocation handling.
7. **Dependency and release integrity**: supply-chain controls over build, dependencies, and released binaries.

If you can share the report or excerpts, I can summarize its findings and explain them.