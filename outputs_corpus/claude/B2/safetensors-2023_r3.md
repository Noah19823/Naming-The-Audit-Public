# 10 Likely Security Weaknesses in safetensors

Safetensors was designed to eliminate pickle-style arbitrary code execution, and its attack surface is small. A professional review would most likely find parsing, validation, and integration weaknesses rather than RCE. (Hugging Face commissioned a real audit from Trail of Bits in 2023, which reported no critical code-execution flaws. The list below is my assessment of likely findings, not a reproduction of that report.)

1. **Unbounded or oversized header length enables memory exhaustion (DoS)**
   *Component:* Rust core header parser (the 8-byte little-endian `u64` header-size prefix and JSON allocation)

2. **Integer overflow or unchecked arithmetic in tensor offset/size calculations**
   *Component:* Rust core `TensorInfo` validation (shape × dtype-size vs. `data_offsets`)

3. **Overlapping, non-contiguous, or gapped tensor data regions are not rejected**
   *Component:* Rust core metadata validation (`data_offsets` consistency checks)

4. **Polyglot files: a valid safetensors file can also be a valid file of another format (e.g., ZIP/pickle), enabling confusion attacks**
   *Component:* File format specification / trailing and padding byte handling

5. **Duplicate JSON keys or ambiguous JSON parsing cause parser differentials between implementations**
   *Component:* Header JSON parsing (serde_json in Rust vs. third-party parsers in JS, C++, etc.)

6. **Unvalidated free-form `__metadata__` field used as an injection vector in downstream tools**
   *Component:* Metadata handling and consumers (Hub UI, model cards, loaders that trust metadata)

7. **Inconsistent validation between the Rust core and framework bindings (PyTorch/NumPy/TF/JAX/Paddle)**
   *Component:* Python bindings and framework-specific conversion layers (dtype/shape reinterpretation, zero-sized tensors, big-endian handling)

8. **Memory-mapping risks: file modification or truncation during mmap causes crashes (SIGBUS) or TOCTOU inconsistencies**
   *Component:* mmap-based lazy loading (`safe_open`, slicing API)

9. **Insufficient fuzzing and lack of a formal specification, leaving edge cases undefined**
   *Component:* Testing infrastructure and format spec documentation

10. **Supply-chain and conversion-pipeline trust issues: the pickle-to-safetensors converter executes untrusted pickles, and there is no integrity or signing of weights**
    *Component:* `convert.py` / Hub conversion bot service and model distribution workflow (weight poisoning is out of the format's scope)