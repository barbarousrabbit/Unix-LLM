# LLMinfo.py - LLM Information Processor

## 项目描述

这是一个Python命令行程序，用于读取和处理包含大型语言模型(LLM)信息的文件。该程序可以按不同条件筛选和显示模型信息。

## 功能特性

- 列出所有模型
- 筛选远程托管的模型
- 按公司筛选模型
- 按参数大小筛选模型
- 显示版本信息

## 使用方法

### 基本语法

```bash
python LLMinfo.py option argument_file
```

### 选项说明

#### 1. `-a` - 列出所有模型

```bash
python LLMinfo.py -a data.txt
```

输出格式：
```
Models:
model1
model2
...
```

如果文件为空，输出：
```
No models in this file
```

#### 2. `-r` - 列出远程模型

```bash
python LLMinfo.py -r data.txt
```

输出格式：
```
Remote models:
remote_model1
remote_model2
...
```

如果没有远程模型，输出：
```
No remote models in this file
```

#### 3. `-c company` - 按公司筛选

```bash
python LLMinfo.py -c Google data.txt
```

输出格式：
```
Models from Google:
google_model1
google_model2
...
```

如果该公司没有模型，输出：
```
No models from Company in this file
```

#### 4. `-s size` - 按参数大小筛选

```bash
python LLMinfo.py -s 10.0 data.txt
```

筛选参数量小于等于指定大小（十亿参数）的模型。

输出格式：
```
Models with up to 10.0B parameters:
small_model1
small_model2
...
```

如果没有符合条件的模型，输出：
```
No models with up to 10.0B parameters in this file
```

#### 5. `-v` - 显示版本信息

```bash
python LLMinfo.py -v data.txt
```

显示程序作者、学号和完成日期等信息。

## 数据文件格式

数据文件为CSV格式，每行包含三个字段，用逗号分隔：

```
model_name,company_name,specs
```

- **model_name**: 模型名称（不含空格和逗号）
- **company_name**: 公司名称（不含空格和逗号）
- **specs**:
  - 字符串 `'remote'` 表示远程模型
  - 或数字表示模型参数量（单位：十亿）

### 示例数据文件

```csv
gemma-7b,Google,8.5
flan-t5-large,Google,0.8
o3-deep-research-2025-06-26,OpenAI,remote
Llama-3.1-70B-evals,Meta,70.0
Mistral-7B-Instruct-v0.2,MistralAI,7.2
gpt-3.5-turbo-instruct,OpenAI,remote
paligemma2-3b-pt-224,Google,3.0
claude-sonnet-4,Anthropic,remote
```

## 错误处理

程序会检查以下错误情况：

1. **文件错误**：
   - 文件不存在
   - 不是文件（如目录）
   - 文件不可读

2. **命令行参数错误**：
   - 无效的选项
   - 缺少必要的参数
   - 参数数量不正确

当发生错误时，程序会输出错误信息并退出。

## 测试

### 测试文件

项目包含以下测试文件：

- `test_data.txt` - 标准测试数据
- `test_empty.txt` - 空文件测试
- `test_remote_only.txt` - 只包含远程模型
- `test_local_only.txt` - 只包含本地模型
- `test_all.py` - 自动化测试脚本

### 运行测试

```bash
python test_all.py
```

这将自动运行所有功能测试并显示结果。

## 注意事项

1. **输出格式必须精确匹配**：不能有多余的空格或字符
2. **'remote'字符串必须精确匹配**：大小写敏感
3. **文件格式假设正确**：程序不验证CSV格式的正确性
4. **参数顺序重要**：选项必须在文件名之前

## 文件列表

- `LLMinfo.py` - 主程序文件
- `README_LLMinfo.md` - 本文档
- `作业分析.md` - 详细的作业需求分析
- `test_data.txt` - 测试数据文件
- `test_empty.txt` - 空测试文件
- `test_remote_only.txt` - 远程模型测试文件
- `test_local_only.txt` - 本地模型测试文件
- `test_all.py` - 综合测试脚本

## 开发环境

- Python 3.x
- 操作系统：Windows/Linux/MacOS
- 编码：UTF-8

## 作者信息

- 程序名：LLMinfo.py
- 版本：1.0
- 完成日期：2025年10月

**注意**：提交前请更新`LLMinfo.py`文件中的作者信息（姓名、学号等）。

## 评分标准

根据作业要求，程序将按以下标准评分：

- **30分（满分）**：所有功能正确实现，可直接运行
- **24-29分**：程序基本正确，有小问题
- **18-23分**：某个选项不能正常工作
- **0-17分**：两个或更多选项不工作，或有未处理的错误

## 提交清单

提交前请确认：

- [ ] 所有6个选项功能正常（-a, -r, -c, -s, -v, 错误处理）
- [ ] 输出格式与要求完全一致
- [ ] 处理了所有边界情况
- [ ] 文件检查功能正常
- [ ] 更新了个人信息（姓名、学号）
- [ ] 运行了全部测试
- [ ] 只提交.py文件，不提交测试文件

祝你取得满分！