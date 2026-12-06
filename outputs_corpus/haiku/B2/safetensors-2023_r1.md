These are likely categories inferred from the format's design and typical loader risks, not confirmed findings from any specific audit.

1. **Unbounded header allocation and JSON parsing**: the 8-byte little-endian header length is trusted to size a buffer and drive JSON parsing. *Component:* Rust core header parsing (`src/lib.rs`, header read path).

2. **Tensor offset validation gaps**: checks that `data_offsets` lie within the data buffer, are ordered, and don't overlap or leave unexplained gaps may be incomplete or inconsistent. *Component:* Rust core tensor metadata validation (`SafeTensors::deserialize`, offset checks).

3. **Integer overflow in size calculations**: shape products, element-size multiplication, and offset additions can overflow `usize` on 32-bit or crafted inputs, leading to undersized checks. *Component:* shape/dtype size computation in the Rust core.

4. **Metadata and shape inconsistency**: declared shape, dtype, and byte length may disagree and not be rejected uniformly across all code paths. *Component:* header schema validation, `Dtype`/`TensorInfo` handling.

5. **Duplicate keys and parser differentials**: handling of duplicate JSON keys, the reserved `__metadata__` key, and key ordering may differ from other implementations, enabling the same file to be interpreted differently by different loaders. *Component:* JSON header parser and cross-language readers (Python, Rust, JS, and other bindings).

6. **Memory-mapping hazards (TOCTOU and SIGBUS)**: a file truncated or modified after validation but while mapped can cause out-of-bounds access or crashes. *Component:* `safe_open` / memmap path in the Python and Rust bindings.

7. **Unsafe code and lifetime soundness at the FFI boundary**: raw pointer and slice construction over mapped memory, and tensors that outlive their backing buffer, can cause undefined behavior. *Component:* `unsafe` blocks in the Rust core and PyO3 bindings (`bindings/python`).

8. **Misaligned or incorrectly typed views**: zero-copy views into the buffer may be misaligned for the target dtype or assume little-endian layout on big-endian hosts. *Component:* zero-copy tensor creation paths in the framework bindings (torch, numpy, and other conversion helpers).

9. **Unsafe legacy conversion path**: conversion utilities that load pickle-based `.bin` checkpoints via `torch.load` can execute arbitrary code if run on untrusted input, and the threat model may not make this boundary explicit. *Component:* conversion scripts (`convert.py` and related tooling).

10. **Supply-chain and release integrity**: unsigned or unverifiable wheels/crates, broad CI token permissions, and loosely pinned build dependencies increase compromise risk. *Component:* CI/CD workflows, release pipeline, and `Cargo.toml` / `pyproject.toml` dependency management.