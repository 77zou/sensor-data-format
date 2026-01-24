#!/usr/bin/env python3
"""
数据格式验证脚本 - 用于验证数据是否符合unified.schema.json
"""

import json
import sys
from pathlib import Path
import jsonschema  # 需要安装: pip install jsonschema

def validate_data(json_file_path):
    """验证JSON文件是否符合Schema"""
    # 加载Schema
    schema_path = Path(__file__).parent.parent / 'unified.schema.json'
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema = json.load(f)
    
    # 加载要验证的数据
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 验证
    try:
        jsonschema.validate(instance=data, schema=schema)
        print(f"✅ 验证通过：{json_file_path}")
        return True
    except jsonschema.exceptions.ValidationError as e:
        print(f"❌ 验证失败：{json_file_path}")
        print(f"   错误信息：{e.message}")
        print(f"   错误路径：{'.'.join(str(v) for v in e.path)}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("用法：python validate.py <json文件路径>")
        sys.exit(1)
    
    success = validate_data(sys.argv[1])
    sys.exit(0 if success else 1)
