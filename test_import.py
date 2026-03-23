#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""简单的导入测试"""

print("Testing imports...")

try:
    from models import Task, TaskStatus, CreateTaskRequest
    print("[OK] models imported")
except Exception as e:
    print(f"[FAIL] models failed: {e}")
    import traceback
    traceback.print_exc()

try:
    from core import task_manager, task_store
    print("[OK] core imported")
except Exception as e:
    print(f"[FAIL] core failed: {e}")
    import traceback
    traceback.print_exc()

try:
    from platforms import get_publisher, get_supported_platforms
    print("[OK] platforms imported")
    print(f"  Supported platforms: {get_supported_platforms()}")
except Exception as e:
    print(f"[FAIL] platforms failed: {e}")
    import traceback
    traceback.print_exc()

try:
    import api
    print("[OK] api imported")
except Exception as e:
    print(f"[FAIL] api failed: {e}")
    import traceback
    traceback.print_exc()

print("\nImport test complete!")
