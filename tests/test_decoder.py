#!/usr/bin/env python3
"""
Test cases for proto2json decoder.

This test file creates protobuf messages using the generated pb2 classes,
serializes them, and then verifies that our decoder produces the expected output.
"""

import sys
import os
import unittest

# Add proto directory to path
proto_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proto')
sys.path.insert(0, proto_dir)

import test_all_types_pb2 as pb2
from proto2json import (
    decode_protobuf,
    decode_protobuf_to_json,
    WIRE_TYPE_VARINT,
    WIRE_TYPE_FIXED64,
    WIRE_TYPE_LENGTH_DELIMITED,
    WIRE_TYPE_FIXED32,
)


class TestVarintFields(unittest.TestCase):
    """Test wire type 0 (varint) fields."""
    
    def test_int32_positive(self):
        """Test positive int32."""
        msg = pb2.TestAllTypes()
        msg.field_int32 = 12345
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('1', result)
        self.assertEqual(result['1']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['1']['value'], 12345)
    
    def test_int32_negative(self):
        """Test negative int32."""
        msg = pb2.TestAllTypes()
        msg.negative_int32 = -100
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('23', result)
        self.assertEqual(result['23']['wire_type'], WIRE_TYPE_VARINT)
        # Negative int32 is encoded as a large unsigned varint
        self.assertIn('as_signed', result['23'])
        self.assertEqual(result['23']['as_signed'], -100)
    
    def test_int64_positive(self):
        """Test positive int64."""
        msg = pb2.TestAllTypes()
        msg.field_int64 = 9876543210
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('2', result)
        self.assertEqual(result['2']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['2']['value'], 9876543210)
    
    def test_int64_negative(self):
        """Test negative int64."""
        msg = pb2.TestAllTypes()
        msg.negative_int64 = -9876543210
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('24', result)
        self.assertEqual(result['24']['wire_type'], WIRE_TYPE_VARINT)
        self.assertIn('as_signed', result['24'])
        self.assertEqual(result['24']['as_signed'], -9876543210)
    
    def test_uint32(self):
        """Test uint32."""
        msg = pb2.TestAllTypes()
        msg.field_uint32 = 4000000000
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('3', result)
        self.assertEqual(result['3']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['3']['value'], 4000000000)
    
    def test_uint64(self):
        """Test large uint64."""
        msg = pb2.TestAllTypes()
        msg.large_uint64 = 18446744073709551615  # max uint64
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('27', result)
        self.assertEqual(result['27']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['27']['value'], 18446744073709551615)
    
    def test_sint32(self):
        """Test sint32 (zigzag encoded)."""
        msg = pb2.TestAllTypes()
        msg.field_sint32 = 100
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('5', result)
        self.assertEqual(result['5']['wire_type'], WIRE_TYPE_VARINT)
        # sint32 uses zigzag encoding, so 100 becomes 200
        self.assertEqual(result['5']['value'], 200)
    
    def test_sint32_negative(self):
        """Test negative sint32 (zigzag encoded)."""
        msg = pb2.TestAllTypes()
        msg.negative_sint32 = -100
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('25', result)
        self.assertEqual(result['25']['wire_type'], WIRE_TYPE_VARINT)
        # sint32 uses zigzag encoding, so -100 becomes 199
        self.assertEqual(result['25']['value'], 199)
    
    def test_sint64(self):
        """Test sint64 (zigzag encoded)."""
        msg = pb2.TestAllTypes()
        msg.field_sint64 = 1000000
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('6', result)
        self.assertEqual(result['6']['wire_type'], WIRE_TYPE_VARINT)
        # sint64 uses zigzag encoding
        self.assertEqual(result['6']['value'], 2000000)
    
    def test_bool_true(self):
        """Test bool true."""
        msg = pb2.TestAllTypes()
        msg.field_bool = True
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('7', result)
        self.assertEqual(result['7']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['7']['value'], 1)
    
    def test_bool_false(self):
        """Test bool false - should not appear in serialized data (default value)."""
        msg = pb2.TestAllTypes()
        msg.field_bool = False
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        # False is default value, not serialized in proto3
        self.assertNotIn('7', result)
    
    def test_enum(self):
        """Test enum field."""
        msg = pb2.TestAllTypes()
        msg.field_enum = pb2.SECOND
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('8', result)
        self.assertEqual(result['8']['wire_type'], WIRE_TYPE_VARINT)
        self.assertEqual(result['8']['value'], 2)  # SECOND = 2


class TestFixed64Fields(unittest.TestCase):
    """Test wire type 1 (64-bit fixed) fields."""
    
    def test_fixed64(self):
        """Test fixed64."""
        msg = pb2.TestAllTypes()
        msg.field_fixed64 = 12345678901234
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('9', result)
        self.assertEqual(result['9']['wire_type'], WIRE_TYPE_FIXED64)
        self.assertEqual(result['9']['as_fixed64'], 12345678901234)
    
    def test_sfixed64(self):
        """Test sfixed64."""
        msg = pb2.TestAllTypes()
        msg.field_sfixed64 = -12345678901234
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('10', result)
        self.assertEqual(result['10']['wire_type'], WIRE_TYPE_FIXED64)
        self.assertEqual(result['10']['as_sfixed64'], -12345678901234)
    
    def test_double(self):
        """Test double."""
        msg = pb2.TestAllTypes()
        msg.field_double = 3.141592653589793
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('11', result)
        self.assertEqual(result['11']['wire_type'], WIRE_TYPE_FIXED64)
        self.assertAlmostEqual(result['11']['as_double'], 3.141592653589793, places=10)
    
    def test_large_fixed64(self):
        """Test large fixed64."""
        msg = pb2.TestAllTypes()
        msg.large_fixed64 = 18446744073709551615  # max uint64
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('28', result)
        self.assertEqual(result['28']['wire_type'], WIRE_TYPE_FIXED64)
        self.assertEqual(result['28']['as_fixed64'], 18446744073709551615)


class TestLengthDelimitedFields(unittest.TestCase):
    """Test wire type 2 (length-delimited) fields."""
    
    def test_string(self):
        """Test string field."""
        msg = pb2.TestAllTypes()
        msg.field_string = "Hello, World!"
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('12', result)
        self.assertEqual(result['12']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
        self.assertEqual(result['12']['type'], 'string')
        self.assertEqual(result['12']['value'], "Hello, World!")
    
    def test_unicode_string(self):
        """Test unicode string field."""
        msg = pb2.TestAllTypes()
        msg.unicode_string = "你好世界 🌍 مرحبا"
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('31', result)
        self.assertEqual(result['31']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
        self.assertEqual(result['31']['type'], 'string')
        self.assertEqual(result['31']['value'], "你好世界 🌍 مرحبا")
    
    def test_bytes(self):
        """Test bytes field."""
        msg = pb2.TestAllTypes()
        msg.field_bytes = b'\xde\xad\xbe\xef\x00\x01\x02\x03'
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('13', result)
        self.assertEqual(result['13']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
        self.assertEqual(result['13']['type'], 'bytes')
        self.assertEqual(result['13']['value'], 'deadbeef00010203')
    
    def test_nested_message(self):
        """Test nested message field."""
        msg = pb2.TestAllTypes()
        msg.field_nested.nested_int = 42
        msg.field_nested.nested_string = "nested"
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('14', result)
        self.assertEqual(result['14']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
        self.assertEqual(result['14']['type'], 'message')
        
        nested = result['14']['value']
        self.assertIn('1', nested)
        self.assertEqual(nested['1']['value'], 42)
        self.assertIn('2', nested)
        self.assertEqual(nested['2']['value'], 'nested')
    
    def test_empty_string(self):
        """Test empty string (should not appear in proto3)."""
        msg = pb2.TestAllTypes()
        msg.empty_string = ""
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        # Empty string is default value, not serialized in proto3
        self.assertNotIn('29', result)
    
    def test_empty_bytes(self):
        """Test empty bytes (should not appear in proto3)."""
        msg = pb2.TestAllTypes()
        msg.empty_bytes = b""
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        # Empty bytes is default value, not serialized in proto3
        self.assertNotIn('30', result)


class TestFixed32Fields(unittest.TestCase):
    """Test wire type 5 (32-bit fixed) fields."""
    
    def test_fixed32(self):
        """Test fixed32."""
        msg = pb2.TestAllTypes()
        msg.field_fixed32 = 12345678
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('15', result)
        self.assertEqual(result['15']['wire_type'], WIRE_TYPE_FIXED32)
        self.assertEqual(result['15']['as_fixed32'], 12345678)
    
    def test_sfixed32(self):
        """Test sfixed32."""
        msg = pb2.TestAllTypes()
        msg.field_sfixed32 = -12345678
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('16', result)
        self.assertEqual(result['16']['wire_type'], WIRE_TYPE_FIXED32)
        self.assertEqual(result['16']['as_sfixed32'], -12345678)
    
    def test_float(self):
        """Test float."""
        msg = pb2.TestAllTypes()
        msg.field_float = 3.14159
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('17', result)
        self.assertEqual(result['17']['wire_type'], WIRE_TYPE_FIXED32)
        self.assertAlmostEqual(result['17']['as_float'], 3.14159, places=4)


class TestRepeatedFields(unittest.TestCase):
    """Test repeated fields."""
    
    def test_repeated_int32(self):
        """Test packed repeated int32."""
        msg = pb2.TestAllTypes()
        msg.repeated_int32.extend([1, 2, 3, 100, 200])
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('18', result)
        # Packed repeated fields are encoded as a single length-delimited field
        self.assertEqual(result['18']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
    
    def test_repeated_string(self):
        """Test repeated string (not packed)."""
        msg = pb2.TestAllTypes()
        msg.repeated_string.extend(["first", "second", "third"])
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('19', result)
        # Repeated strings are not packed, so they appear as array
        self.assertIsInstance(result['19'], list)
        self.assertEqual(len(result['19']), 3)
        self.assertEqual(result['19'][0]['value'], 'first')
        self.assertEqual(result['19'][1]['value'], 'second')
        self.assertEqual(result['19'][2]['value'], 'third')
    
    def test_repeated_nested(self):
        """Test repeated nested message."""
        msg = pb2.TestAllTypes()
        nested1 = msg.repeated_nested.add()
        nested1.nested_int = 1
        nested1.nested_string = "one"
        nested2 = msg.repeated_nested.add()
        nested2.nested_int = 2
        nested2.nested_string = "two"
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('20', result)
        self.assertIsInstance(result['20'], list)
        self.assertEqual(len(result['20']), 2)
        
        self.assertEqual(result['20'][0]['value']['1']['value'], 1)
        self.assertEqual(result['20'][0]['value']['2']['value'], 'one')
        self.assertEqual(result['20'][1]['value']['1']['value'], 2)
        self.assertEqual(result['20'][1]['value']['2']['value'], 'two')
    
    def test_repeated_fixed32(self):
        """Test packed repeated fixed32."""
        msg = pb2.TestAllTypes()
        msg.repeated_fixed32.extend([100, 200, 300])
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('21', result)
        # Packed repeated fixed32 fields are encoded as length-delimited
        self.assertEqual(result['21']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)
    
    def test_repeated_double(self):
        """Test packed repeated double."""
        msg = pb2.TestAllTypes()
        msg.repeated_double.extend([1.1, 2.2, 3.3])
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertIn('22', result)
        # Packed repeated double fields are encoded as length-delimited
        self.assertEqual(result['22']['wire_type'], WIRE_TYPE_LENGTH_DELIMITED)


class TestDeepNesting(unittest.TestCase):
    """Test deeply nested messages."""
    
    def test_deep_nesting(self):
        """Test deeply nested message structure."""
        msg = pb2.DeepNested()
        msg.level1.level2.level3.deep_value = 12345
        msg.level1.level2.level3.deep_string = "deep inside"
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        
        # Navigate through nested structure
        self.assertIn('1', result)
        level1 = result['1']['value']
        self.assertIn('1', level1)
        level2 = level1['1']['value']
        self.assertIn('1', level2)
        level3 = level2['1']['value']
        
        self.assertEqual(level3['1']['value'], 12345)
        self.assertEqual(level3['2']['value'], 'deep inside')


class TestComplexMessage(unittest.TestCase):
    """Test complex message with multiple field types."""
    
    def test_complex_message(self):
        """Test message with many different field types."""
        msg = pb2.TestAllTypes()
        msg.field_int32 = 100
        msg.field_int64 = 200
        msg.field_uint32 = 300
        msg.field_bool = True
        msg.field_string = "test string"
        msg.field_bytes = b'\x01\x02\x03'
        msg.field_double = 1.5
        msg.field_float = 2.5
        msg.field_fixed64 = 400
        msg.field_fixed32 = 500
        msg.field_nested.nested_int = 600
        msg.field_nested.nested_string = "nested test"
        msg.repeated_string.extend(["a", "b", "c"])
        
        data = msg.SerializeToString()
        result = decode_protobuf(data)
        
        # Verify all fields are present
        self.assertEqual(result['1']['value'], 100)
        self.assertEqual(result['2']['value'], 200)
        self.assertEqual(result['3']['value'], 300)
        self.assertEqual(result['7']['value'], 1)  # bool True
        self.assertEqual(result['12']['value'], "test string")
        self.assertEqual(result['13']['value'], '010203')
        self.assertAlmostEqual(result['11']['as_double'], 1.5, places=5)
        self.assertAlmostEqual(result['17']['as_float'], 2.5, places=5)
        self.assertEqual(result['9']['as_fixed64'], 400)
        self.assertEqual(result['15']['as_fixed32'], 500)
        self.assertEqual(result['14']['value']['1']['value'], 600)
        self.assertEqual(result['14']['value']['2']['value'], "nested test")
        self.assertEqual(len(result['19']), 3)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases."""
    
    def test_empty_message(self):
        """Test empty message."""
        msg = pb2.TestAllTypes()
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        self.assertEqual(result, {})
    
    def test_empty_bytes_input(self):
        """Test empty bytes input."""
        result = decode_protobuf(b'')
        self.assertEqual(result, {})
    
    def test_zero_values(self):
        """Test that zero values are not serialized in proto3."""
        msg = pb2.TestAllTypes()
        msg.field_int32 = 0
        msg.field_string = ""
        msg.field_bool = False
        data = msg.SerializeToString()
        
        result = decode_protobuf(data)
        # Proto3 doesn't serialize default values
        self.assertNotIn('1', result)
        self.assertNotIn('12', result)
        self.assertNotIn('7', result)


class TestJsonOutput(unittest.TestCase):
    """Test JSON string output."""
    
    def test_json_output(self):
        """Test decode_protobuf_to_json function."""
        msg = pb2.TestAllTypes()
        msg.field_int32 = 42
        msg.field_string = "hello"
        data = msg.SerializeToString()
        
        json_str = decode_protobuf_to_json(data)
        
        import json
        parsed = json.loads(json_str)
        
        self.assertEqual(parsed['1']['value'], 42)
        self.assertEqual(parsed['12']['value'], 'hello')
    
    def test_json_output_compact(self):
        """Test compact JSON output."""
        msg = pb2.TestAllTypes()
        msg.field_int32 = 42
        data = msg.SerializeToString()
        
        json_str = decode_protobuf_to_json(data, indent=None)
        
        # Should be a single line
        self.assertNotIn('\n', json_str)


if __name__ == '__main__':
    # Print test info
    print("=" * 60)
    print("Protobuf to JSON Decoder Tests")
    print("=" * 60)
    print()
    
    # Run tests
    unittest.main(verbosity=2)
