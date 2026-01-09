#!/usr/bin/env python3
"""
Basic usage example for proto2json.

This example demonstrates how to decode protobuf binary data to JSON.
"""
import os
from proto2json import decode_protobuf, decode_protobuf_to_json

if __name__ == '__main__':
    # 读取二进制文件的bytes
    blob_path = os.path.join(os.path.dirname(__file__), 'my-blob')
    with open(blob_path, 'rb') as f:
        protobuf_bytes = f.read()
    
    # 解码为字典
    result = decode_protobuf(protobuf_bytes)
    print("Decoded as dict:")
    print(result)
    print()
    
    # 解码为 JSON 字符串
    json_str = decode_protobuf_to_json(protobuf_bytes)
    print("Decoded as JSON:")
    print(json_str)

