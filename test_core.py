#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试核心功能"""

import asyncio
from models import Task, TaskStatus, CreateTaskRequest
from core import task_manager
from platforms import get_publisher, get_supported_platforms

print("=== Testing Core Functionality ===")
print()

print("1. Supported platforms:", get_supported_platforms())
print()

print("2. Creating a test task...")
request = CreateTaskRequest(
    title="测试发布 - 我的第一条内容",
    image_url="https://example.com/image.jpg",
    platforms=["xiaohongshu", "kuaishou", "douyin"]
)
task = task_manager.create_task(request, start_processing=False)
print(f"   Task created: {task.task_id}")
print(f"   Status: {task.status}")
print(f"   Title: {task.title}")
print()

print("3. Testing platform publishers (mock)...")
async def test_publishers():
    for name in get_supported_platforms():
        publisher = get_publisher(name)
        print(f"   - Testing {name}...")
        url = await publisher.publish(title="Test", image_url="https://example.com/image.jpg")
        print(f"     Result: {url}")

asyncio.run(test_publishers())
print()

print("4. Task list:")
tasks = task_manager.list_tasks()
for t in tasks:
    print(f"   - {t.title} ({t.status})")

print()
print("=== All tests passed! ===")
print()
print("Next steps:")
print("  1. Install dependencies: pip install -r requirements.txt")
print("  2. Start server: python main.py")
print("  3. Visit: http://localhost:8000/docs")
