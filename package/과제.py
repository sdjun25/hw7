

import os
import subprocess

# 사용자 설정
PACKAGE_NAME = "mypackage"
GITHUB_URL = "https://github.com/USERNAME/mypackage.git"  # 본인 GitHub URL로 바꿀 것

# 1️⃣ 폴더 생성
os.makedirs(f"{PACKAGE_NAME}/{PACKAGE_NAME}", exist_ok=True)
os.makedirs(f"{PACKAGE_NAME}/tests", exist_ok=True)

# 2️⃣ 파일 생성

# __init__.py
with open(f"{PACKAGE_NAME}/{PACKAGE_NAME}/__init__.py", "w") as f:
    f.write("from .module1 import greet\n")

# module1.py
with open(f"{PACKAGE_NAME}/{PACKAGE_NAME}/module1.py", "w") as f:
    f.write("""def greet(name: str) -> str:
    \"\"\"주어진 이름으로 인사 메시지 반환\"\"\"
    return f"Hello, {name}!"
""")

# test_module1.py
with open(f"{PACKAGE_NAME}/tests/test_module1.py", "w") as f:
    f.write("""from mypackage import greet

def test_greet():
    assert greet("Alice") == "Hello, Alice!"
""")

# setup.py
with open(f"{PACKAGE_NAME}/setup.py", "w") as f:
    f.write(f"""from setuptools import setup, find_packages

setup(
    name="{PACKAGE_NAME}",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    description="My first custom Python package",
    author="Your Name",
    python_requires='>=3.8',
)
""")

# README.md
with open(f"{PACKAGE_NAME}/README.md", "w") as f:
    f.write(f"""# {PACKAGE_NAME}

간단한 인사말을 반환하는 Python 패키지 예제입니다.

## 사용 예시

```python
from {PACKAGE_NAME} import greet

print(greet("Alice"))

