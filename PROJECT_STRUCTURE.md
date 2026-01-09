# proto2json - 项目结构说明

## 📁 项目结构

```
proto2json/                           # 项目根目录
├── proto2json/                       # 主包目录（用户可导入）
│   ├── __init__.py                   # 包初始化，导出公共API
│   └── decoder.py                    # 核心解码逻辑
│
├── tests/                            # 测试目录（不会被打包）
│   ├── __init__.py                   # 测试包初始化
│   ├── test_decoder.py               # 单元测试
│   └── proto/                        # 测试用的protobuf定义
│       ├── test_all_types.proto      # 测试proto文件
│       └── test_all_types_pb2.py     # 生成的Python类
│
├── examples/                         # 示例目录（不会被打包）
│   ├── README.md                     # 示例说明
│   ├── basic_usage.py                # 基础使用示例
│   └── my-blob                       # 示例数据文件
│
├── pyproject.toml                    # 现代Python项目配置（推荐）
├── setup.py                          # 传统安装脚本（兼容性）
├── MANIFEST.in                       # 打包文件清单
├── .gitignore                        # Git忽略文件
├── README.md                         # 项目说明文档
├── LICENSE                           # MIT许可证
└── PUBLISHING.md                     # 发布指南
```

## 🎯 用户使用方式

用户安装后，**只能使用**以下导入方式：

```python
from proto2json import decode_protobuf, decode_protobuf_to_json
from proto2json import WIRE_TYPE_VARINT, WIRE_TYPE_FIXED64, WIRE_TYPE_LENGTH_DELIMITED, WIRE_TYPE_FIXED32
```

**不能**使用以下方式（测试文件不会被打包）：
```python
# ❌ 这些会失败
from proto2json.test_decoder import TestVarintFields  # test_decoder.py 不在包中
from proto2json.proto import test_all_types_pb2        # proto/ 目录不在包中
```

## 📦 打包内容

### 会被打包的内容：
- `proto2json/__init__.py` - 包入口
- `proto2json/decoder.py` - 核心代码
- `README.md` - 项目说明
- `LICENSE` - 许可证文件

### 不会被打包的内容：
- `tests/` - 测试代码（开发时使用）
- `examples/` - 示例代码（文档参考）
- `__pycache__/` - Python缓存
- `.gitignore` - Git配置

## 🔧 配置文件说明

### pyproject.toml
现代Python项目的标准配置文件，包含：
- 包名和版本
- 依赖项
- 作者信息
- 分类标签
- 项目URL

### setup.py
传统的安装脚本，提供与旧工具的兼容性。

### MANIFEST.in
控制源码分发包（.tar.gz）中包含哪些额外文件。

## 🧪 开发和测试

### 运行测试
```bash
# 方式1：使用 unittest
python -m unittest discover tests/

# 方式2：使用 pytest（需要安装）
pip install pytest
pytest tests/

# 方式3：直接运行测试文件
python tests/test_decoder.py
```

### 运行示例
```bash
# 从项目根目录运行
PYTHONPATH=. python3 examples/basic_usage.py

# 或安装后运行
pip install -e .  # 开发模式安装
python3 examples/basic_usage.py
```

## 🚀 发布流程

详见 [PUBLISHING.md](PUBLISHING.md)

简要步骤：
1. 更新版本号（3个文件）
2. 更新 README 和 CHANGELOG
3. 构建包：`python -m build`
4. 检查：`twine check dist/*`
5. 测试上传：`twine upload --repository testpypi dist/*`
6. 正式发布：`twine upload dist/*`

## 📝 版本管理

版本号定义在3个地方（需保持一致）：
1. `proto2json/__init__.py` - `__version__ = '1.0.0'`
2. `pyproject.toml` - `version = "1.0.0"`
3. `setup.py` - `version="1.0.0"`

## 🔐 隐私和安全

当前配置文件中的占位符需要替换：
- `your.email@example.com` → 你的真实邮箱
- `yourusername` → 你的GitHub用户名

建议在发布前更新这些信息。

## 📚 文档位置

- **用户文档**: README.md（会显示在PyPI页面）
- **开发文档**: 本文件（PROJECT_STRUCTURE.md）
- **发布文档**: PUBLISHING.md
- **示例文档**: examples/README.md
- **API文档**: proto2json/__init__.py 和 decoder.py 的docstring

## ✅ 检查清单

发布前确认：
- [ ] 所有测试通过
- [ ] 版本号已同步更新
- [ ] README.md 内容完整
- [ ] 邮箱和GitHub URL已更新
- [ ] LICENSE 文件存在
- [ ] .gitignore 配置正确
- [ ] 包可以正常导入
- [ ] 示例代码可以运行

## 🎉 完成状态

- ✅ 项目结构重组
- ✅ 测试文件移至 tests/
- ✅ 示例文件移至 examples/
- ✅ 创建 pyproject.toml
- ✅ 创建 setup.py
- ✅ 创建 README.md
- ✅ 创建 LICENSE
- ✅ 创建 .gitignore
- ✅ 创建 MANIFEST.in
- ✅ 清理包目录（移除test_decoder.py和proto/）
- ✅ 更新所有导入路径
- ✅ 测试包导入成功
- ✅ 测试示例代码运行成功

**项目已准备好发布到PyPI！** 🚀
