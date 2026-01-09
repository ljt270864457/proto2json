# Publishing Guide for proto2json

本文档说明如何将 `proto2json` 包发布到 PyPI。

## 📋 发布前检查清单

在发布之前，请确保：

- [ ] 所有测试通过
- [ ] 版本号已更新（`pyproject.toml`, `setup.py`, `proto2json/__init__.py`）
- [ ] README.md 已更新
- [ ] CHANGELOG 已更新
- [ ] 邮箱和 GitHub URL 已在配置文件中更新

## 🔧 准备工作

### 1. 安装发布工具

```bash
pip install build twine
```

### 2. 更新个人信息

在以下文件中更新你的信息：

**pyproject.toml:**
```toml
authors = [
    {name = "Liu Jiatian", email = "your.email@example.com"}
]
[project.urls]
Homepage = "https://github.com/yourusername/proto2json"
```

**setup.py:**
```python
author="Liu Jiatian",
author_email="your.email@example.com",
url="https://github.com/yourusername/proto2json",
```

### 3. 运行测试

```bash
# 运行单元测试
python -m pytest tests/

# 或使用 unittest
python -m unittest discover tests/
```

## 📦 构建包

### 清理旧的构建文件

```bash
rm -rf build/ dist/ *.egg-info
```

### 构建分发包

```bash
python -m build
```

这会在 `dist/` 目录下生成两个文件：
- `proto2json-1.0.0.tar.gz` (源码分发)
- `proto2json-1.0.0-py3-none-any.whl` (wheel 分发)

## 🧪 测试包

### 在本地测试安装

```bash
# 创建虚拟环境测试
python -m venv test_env
source test_env/bin/activate  # Windows: test_env\Scripts\activate

# 从构建的包安装
pip install dist/proto2json-1.0.0-py3-none-any.whl

# 测试导入
python -c "from proto2json import decode_protobuf; print('Import successful!')"

# 退出虚拟环境
deactivate
```

### 检查包内容

```bash
# 检查 wheel 文件
python -m zipfile -l dist/proto2json-1.0.0-py3-none-any.whl

# 检查包元数据
twine check dist/*
```

## 🚀 发布到 PyPI

### 方式一：发布到 Test PyPI（推荐先测试）

```bash
# 上传到 Test PyPI
twine upload --repository testpypi dist/*
```

你需要：
1. 在 https://test.pypi.org/ 注册账号
2. 创建 API token
3. 输入用户名（`__token__`）和密码（API token）

测试安装：
```bash
pip install --index-url https://test.pypi.org/simple/ proto2json
```

### 方式二：发布到正式 PyPI

```bash
# 上传到 PyPI
twine upload dist/*
```

你需要：
1. 在 https://pypi.org/ 注册账号
2. 创建 API token
3. 输入用户名（`__token__`）和密码（API token）

## 🔐 使用 .pypirc 简化上传

创建 `~/.pypirc` 文件：

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
username = __token__
password = pypi-YOUR-API-TOKEN-HERE

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-YOUR-TEST-API-TOKEN-HERE
```

然后可以直接运行：
```bash
twine upload --repository testpypi dist/*  # 测试
twine upload dist/*                          # 正式发布
```

## ✅ 发布后验证

### 1. 检查 PyPI 页面

访问：https://pypi.org/project/proto2json/

确认：
- 版本号正确
- README 显示正常
- 元数据完整

### 2. 测试安装

```bash
# 在新环境中测试
python -m venv verify_env
source verify_env/bin/activate
pip install proto2json

# 测试功能
python -c "
from proto2json import decode_protobuf
data = b'\x08\x96\x01'
result = decode_protobuf(data)
print('Success:', result)
"

deactivate
```

## 📝 版本更新流程

发布新版本时：

1. **更新版本号** (3个地方):
   - `proto2json/__init__.py` 的 `__version__`
   - `pyproject.toml` 的 `version`
   - `setup.py` 的 `version`

2. **更新 CHANGELOG**:
   在 README.md 的 Changelog 部分添加新版本说明

3. **提交更改**:
   ```bash
   git add .
   git commit -m "Bump version to x.y.z"
   git tag -a vx.y.z -m "Version x.y.z"
   git push origin main --tags
   ```

4. **重新构建和发布**:
   ```bash
   rm -rf build/ dist/ *.egg-info
   python -m build
   twine check dist/*
   twine upload dist/*
   ```

## 🐛 常见问题

### 问题：包名已被占用
```
ERROR: HTTPError: 403 Forbidden
```
**解决**: 在 PyPI 网站上搜索确认包名是否可用

### 问题：版本号已存在
```
ERROR: HTTPError: 400 Bad Request
```
**解决**: 无法覆盖已发布的版本，需要更新版本号

### 问题：twine 上传失败
**解决**: 
1. 确认 API token 正确
2. 使用 `--verbose` 查看详细错误: `twine upload --verbose dist/*`

### 问题：README 在 PyPI 上显示不正常
**解决**:
1. 确认 `long_description_content_type="text/markdown"`
2. 使用 `twine check dist/*` 检查
3. 在 Test PyPI 上先测试

## 📚 相关链接

- PyPI 官网: https://pypi.org/
- Test PyPI: https://test.pypi.org/
- Python 打包指南: https://packaging.python.org/
- Twine 文档: https://twine.readthedocs.io/

## 🎉 首次发布

如果这是你第一次发布 Python 包，恭喜！🎊

记得在发布后：
1. 在 GitHub 上创建 Release
2. 在社交媒体分享
3. 更新项目文档
4. 回复用户反馈和 Issues
