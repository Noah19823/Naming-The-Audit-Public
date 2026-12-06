1. **Unbounded header-length allocation.** The 8-byte little-endian header size is not always checked against the actual file length before allocation or slicing, which can cause large allocations or panics. *Component:* header parsing in the Rust core (`SafeTensors::deserialize`) and the Python `safe_open` path.

2. **JSON header resource exhaustion.** Very large or deeply nested JSON headers, or large `__metadata__` maps, can drive CPU and memory consumption. *Component:* header JSON parsing (serde_json and the equivalent parsers in the other bindings).

3. **Incomplete tensor-offset validation.** Checks may miss overlapping, out-of-order, or gapped `data_offsets`, or mismatches between offsets and `shape × dtype` size. *Component:* tensor metadata validation in the core library.

4. **Integer overflow in size arithmetic.** Products of shape dimensions and byte offsets can overflow, especially on 32-bit targets or when `usize` and `u64` are mixed. *Component:* size and offset calculations in the Rust core and the Python/JS bindings.

5. **Memory-mapping hazards.** Concurrent modification or truncation of a mapped file creates TOCTOU issues and SIGBUS-style crashes, and mapped views may be accessed beyond valid bounds. *Component:* `safe_open` and the `memmap2`-based file access in Rust and Python.

6. **Validation gap between header and data.** Headers are validated, but tensor contents and the consistency of the whole file are often not checked until access, so malformed files can pass initial loading. *Component:* lazy tensor access (`get_tensor`/`get_slice`) and framework bridges (PyTorch, NumPy, JAX, TensorFlow).

7. **Parser differentials across bindings.** Rust, Python, JavaScript, and other implementations may accept or reject the same malformed file differently, which matters if one component validates a file and another trusts it. *Component:* the multi-language bindings and their conformance test suites.

8. **Trust in free-form metadata.** `__metadata__` is an arbitrary string map, and downstream tools may treat its fields as configuration, paths, or code-adjacent instructions without validation. *Component:* metadata handling in consumers and loaders built on the format.

9. **Unsafe fallbacks in conversion tooling.** Conversion scripts may fall back to `torch.load`/pickle on failure, reintroducing arbitrary code execution for files that were supposed to be safe. *Component:* conversion utilities (e.g., `convert.py`) and Hub auto-conversion paths.

10. **Insufficient fuzzing and unsafe-code scrutiny.** Fuzzing coverage of header and offset parsing may be limited, and any `unsafe` blocks in the Rust core and bindings need formal justification and continuous testing. *Component:* the test and CI infrastructure, and `unsafe` regions in the Rust core and FFI layers.