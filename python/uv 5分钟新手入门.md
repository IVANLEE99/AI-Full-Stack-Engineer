# uv 5分钟新手入门

> 目标：5分钟掌握 uv 的安装、创建项目、管理依赖、运行代码和锁定依赖。
>
> 适用环境：macOS / Linux，Windows 用户可参考对应命令。

## 一、uv 是什么？

uv 是一个现代 Python 工具，由 Astral 开发，主要用于：

- 管理 Python 版本
- 创建虚拟环境
- 安装和管理依赖
- 管理 Python 项目
- 锁定依赖版本，保证项目环境一致

可以简单理解为：

| 传统 Python 工具            | uv 对应功能              |
| ----------------------- | -------------------- |
| `python -m venv`        | `uv venv`            |
| `pip install`           | `uv pip install`     |
| `pip freeze`            | `uv pip freeze`      |
| 手动管理 `requirements.txt` | `uv add` + `uv.lock` |
| 手动激活环境后运行               | `uv run`             |

**新项目推荐使用 `uv init`、`uv add`、`uv run` 这一套项目管理模式。**

---

## 二、第一步：安装 uv

macOS 使用 Homebrew：

```bash
brew install uv
```

检查是否安装成功：

```bash
uv --version
```

如果输出类似：

```text
uv 0.x.x
```

说明安装成功。

如果没有安装 Homebrew，也可以使用官方安装脚本：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

官方文档：

[https://docs.astral.sh/uv/](https://docs.astral.sh/uv/)

---

## 三、第二步：创建 Python 项目

创建一个名为 `uv-demo` 的项目：

```bash
uv init uv-demo
```

进入项目：

```bash
cd uv-demo
```

项目目录大致如下：

```text
uv-demo/
├── .python-version
├── pyproject.toml
└── main.py
```

文件说明：

| 文件                | 作用                |
| ----------------- | ----------------- |
| `.python-version` | 指定项目使用的 Python 版本 |
| `pyproject.toml`  | 项目配置和依赖声明         |
| `main.py`         | Python 程序入口       |

查看项目配置：

```bash
cat pyproject.toml
```

---

## 四、第三步：创建虚拟环境

执行：

```bash
uv venv
```

默认会在当前项目目录创建：

```text
uv-demo/
├── .venv/
├── pyproject.toml
└── main.py
```

`.venv` 是项目专属的 Python 虚拟环境。

如果需要指定 Python 版本：

```bash
uv venv --python 3.12
```

如果本机没有对应版本，uv 可以协助下载 Python。

### 需要激活虚拟环境吗？

不需要。

uv 可以通过 `uv run` 自动使用项目环境。

当然，也可以手动激活：

```bash
source .venv/bin/activate
```

退出：

```bash
deactivate
```

---

## 五、第四步：安装依赖

例如安装 Faker：

```bash
uv add Faker
```

这条命令会：

1. 将 Faker 添加到 `pyproject.toml`
2. 创建或更新虚拟环境
3. 安装 Faker
4. 创建或更新 `uv.lock`

查看依赖：

```bash
uv tree
```

查看项目配置：

```bash
cat pyproject.toml
```

你会看到类似：

```toml
[project]
name = "uv-demo"
version = "0.1.0"
dependencies = [
    "faker>=...",
]
```

这里的版本范围由 uv 根据安装时的版本生成。

### 安装开发依赖

例如安装 pytest：

```bash
uv add --dev pytest
```

开发依赖会被单独记录，不作为项目运行时依赖。

---

## 六、第五步：编写并运行 Python 代码

编辑 `main.py`：

```python
from faker import Faker

fake = Faker()

print(fake.name())
print(fake.email())
print(fake.address())
```

运行：

```bash
uv run python main.py
```

输出示例：

```text
John Smith
john.smith@example.com
123 Main Street
```

每次运行都会生成不同的随机数据。

### uv run 做了什么？

```bash
uv run python main.py
```

可以理解为：

```text
检查项目环境
    ↓
同步项目依赖
    ↓
使用项目虚拟环境
    ↓
运行 main.py
```

因此不需要先手动执行：

```bash
source .venv/bin/activate
```

---

## 七、第六步：理解 uv.lock

这是 uv 很重要的一个概念。

### pyproject.toml

记录项目声明的依赖。

例如：

```toml
[project]
dependencies = [
    "faker>=...",
]
```

表示项目需要 Faker。

### uv.lock

记录实际解析出的依赖版本及相关信息，包括依赖树中的具体版本。

可以理解为：

```text
pyproject.toml
    ↓
声明需要什么依赖

uv.lock
    ↓
记录最终解析出的具体依赖版本
```

团队开发时，建议提交这两个文件：

```text
pyproject.toml
uv.lock
```

其他开发者克隆项目后执行：

```bash
uv sync
```

即可按照锁文件同步依赖。

如果希望严格按照锁文件同步，不允许重新解析依赖：

```bash
uv sync --locked
```

---

## 八、常用命令速查

| 命令                      | 作用              |
| ----------------------- | --------------- |
| `uv --version`          | 查看 uv 版本        |
| `uv init`               | 创建项目            |
| `uv venv`               | 创建虚拟环境          |
| `uv add requests`       | 添加项目依赖          |
| `uv add --dev pytest`   | 添加开发依赖          |
| `uv remove requests`    | 移除依赖            |
| `uv sync`               | 同步项目依赖          |
| `uv run python main.py` | 运行 Python 程序    |
| `uv tree`               | 查看依赖树           |
| `uv lock`               | 更新锁文件           |
| `uv python list`        | 查看可用的 Python 版本 |

---

## 九、uv pip 和 uv add 的区别

这两个命令容易混淆。

### uv pip install

```bash
uv pip install Faker
```

用于直接向某个 Python 环境安装包。

它更接近传统的：

```bash
pip install Faker
```

默认情况下，uv 会查找当前激活的环境或项目环境；也可以明确指定：

```bash
uv pip install --python .venv/bin/python Faker
```

注意：`uv pip install` 不会自动将依赖声明写入 `pyproject.toml`。

### uv add

```bash
uv add Faker
```

用于管理项目依赖。

它会更新：

```text
pyproject.toml
uv.lock
```

**新项目优先使用 `uv add`，临时安装包或管理独立环境时使用 `uv pip install`。**

---

## 十、5分钟练习任务

按照以下步骤，完成第一个 uv 项目：

```bash
# 1. 创建项目
uv init uv-demo

# 2. 进入项目
cd uv-demo

# 3. 安装 Faker
uv add Faker

# 4. 修改 main.py，调用 Faker 生成随机姓名

# 5. 运行项目
uv run python main.py

# 6. 查看依赖树
uv tree
```

完成后，检查项目中是否存在：

```text
uv-demo/
├── .venv/
├── .python-version
├── main.py
├── pyproject.toml
└── uv.lock
```

### 学习验收标准

- [ ] 能解释 uv 是什么
- [ ] 能独立创建 Python 项目
- [ ] 能使用 uv 创建虚拟环境
- [ ] 能使用 `uv add` 安装依赖
- [ ] 能使用 `uv run` 运行代码
- [ ] 能解释 `pyproject.toml` 和 `uv.lock` 的区别

---

## 下一步学习建议

掌握 uv 后，可以继续学习：

1. Python 虚拟环境与依赖隔离原理
2. `pyproject.toml` 配置
3. FastAPI 项目初始化
4. 使用 uv 管理 FastAPI、Pydantic、Redis 等依赖
5. 使用 uv 构建可复现的 AI Agent 开发环境
