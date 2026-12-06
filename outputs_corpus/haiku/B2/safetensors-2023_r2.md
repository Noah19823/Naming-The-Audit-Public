1. **Unbounded or weakly bounded header length allocation:** The 8-byte header-size prefix can drive large allocations or long parse times before validation. *Component: header parser (Rust core `SafeTensors::deserialize`, Python bindings).*

2. **Integer overflow and offset arithmetic in tensor bounds checks:** `data_offsets`, shape × dtype size products, and their sums can overflow on 32-bit or unchecked paths, allowing out-of-bounds views. *Component: tensor metadata validation and offset computation.*

3. **Incomplete validation of tensor layout:** Checks may not fully enforce non-overlap, contiguity, full coverage of the data buffer, or alignment, so crafted files can present ambiguous or inconsistent tensor views. *Component: header validation logic.*

4. **Duplicate or ambiguous JSON keys and parser differences:** Behavior on duplicate keys, non-standard JSON values (e.g., NaN/Infinity), and Unicode edge cases can differ across language implementations, creating parser-differential risks. *Component: JSON header parsing across Rust, Python, and other bindings.*

5. **Memory-mapping hazards:** Files truncated or modified after mmap can cause SIGBUS or undefined behavior, and the TOCTOU window between validation and use is a concern for shared or network-mounted storage. *Component: mmap loading path (`safe_open`, memory-mapped file handling).*

6. **`unsafe` code blocks in the Rust core and bindings:** Raw pointer manipulation for zero-copy views and dtype reinterpretation needs ongoing auditing for soundness, lifetime, and aliasing errors. *Component: Rust core unsafe sections and PyO3 bindings.*

7. **Inconsistent validation across framework integrations:** Loaders for PyTorch, NumPy, JAX, TensorFlow, and Flax may apply weaker checks or convert dtypes in ways that bypass core validation. *Component: framework-specific loader and conversion modules.*

8. **No built-in integrity or authenticity verification:** The format has no signatures or mandatory checksums, so tampering with weights, metadata, or sharded index files is undetectable without external mechanisms. *Component: format specification and threat model (metadata/index handling).*

9. **Path handling in sharded model index files:** `model.safetensors.index.json` maps tensor names to shard filenames, so unsanitized paths could enable traversal outside the model directory. *Component: sharded loading and index resolution.*

10. **Trust boundary and conversion pipeline risks:** Automated conversion services (e.g., Hub conversion bots) that convert pickle-based checkpoints to safetensors run with elevated privileges and handle untrusted input, and the threat model must clearly state that "safe" means no code execution, not that content is benign (poisoned or backdoored weights are out of scope). *Component: conversion tooling and deployment/threat model documentation.*