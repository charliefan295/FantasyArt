"""独立运行种子数据脚本"""
import asyncio
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(__file__))

from app.seed import seed_templates

if __name__ == "__main__":
    print("正在导入种子模板数据...")
    asyncio.run(seed_templates())
    print("完成！")
