# 眼神数据转换适配器
# 功能：将原始眼神数据转换为统一格式

#!/usr/bin/env python3
"""
眼神模块数据转换适配器 - 由邹淇琦提供
！！！模块同学：调用 transform_eye_data() 函数即可将你的原始数据转换为统一格式
"""

import json
from datetime import datetime, timezone

def transform_eye_data(raw_data, session_id, user_id):
    """
    将眼神原始数据转换为统一格式（后续可更改）
    
    参数：
        raw_data: 你的原始数据字典，应包含？？？：
            gaze_x (数字)
            gaze_y (数字)  
            is_blink (布尔值或0/1)
            pupil_size (数字)
            timestamp (可选，Unix时间戳毫秒)
        session_id: 会话ID（由合并服务提供）
        user_id: 用户标识符
    
    返回：
        符合统一格式的字典
    """
    # 1. 处理时间戳
    if 'timestamp' in raw_data:
        # 假设原始时间戳为毫秒级Unix时间戳
        dt = datetime.fromtimestamp(raw_data['timestamp']/1000, timezone.utc)
        iso_time = dt.isoformat().replace('+00:00', 'Z')
    else:
        iso_time = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
    
    # 2. 构建统一格式
    unified_format = {
        "session_id": session_id,
        "timestamp": iso_time,
        "user_id": user_id,
        "data": {
            "eye_tracking": {
                "gaze_point": {
                    "x": float(raw_data.get('gaze_x', 0.0)),
                    "y": float(raw_data.get('gaze_y', 0.0))
                },
                "blink": bool(raw_data.get('is_blink', False)),
                "pupil_diameter": float(raw_data.get('pupil_size', 3.5))
            }
        }
    }
    
    return unified_format

# 使用示例
if __name__ == "__main__":
    # 假设这是模块同学的原始数据
    my_raw_data = {
        'gaze_x': 100.5,
        'gaze_y': 300.2,
        'is_blink': 1,
        'pupil_size': 3.7,
        'timestamp': 1678886400123
    }
    
    # 调用转换函数（session_id和user_id在实际中由合并服务提供）
    result = transform_eye_data(my_raw_data, "sess_001", "user_123")
    
    # 输出转换结果
    print("转换后的统一格式数据：")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # 模块同学：将这个结果发送给[你的名字]即可
