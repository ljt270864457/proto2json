# Examples

This directory contains usage examples for the `proto2json` package.

## basic_usage.py

Basic example demonstrating how to decode protobuf binary data.

### Running the example

```bash
# From the project root directory
python examples/basic_usage.py
```

or

```bash
# From the examples directory
cd examples
python basic_usage.py
```

### What it does

1. Reads a protobuf binary file (`my-blob`)
2. Decodes it to a Python dictionary
3. Decodes it to a JSON string
4. Prints both results

## Creating your own examples

```python
from proto2json import decode_protobuf, decode_protobuf_to_json

# Your protobuf bytes
data = b'\x08\x96\x01\x12\x07testing'

# Decode to dict
result = decode_protobuf(data)
print(result)

# Decode to JSON
json_str = decode_protobuf_to_json(data, indent=2)
print(json_str)
```
