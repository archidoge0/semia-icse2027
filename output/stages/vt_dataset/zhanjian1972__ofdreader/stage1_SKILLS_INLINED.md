---
name: ofdreader
description: OFD 文档读取和转换工具。支持从 OFD（Open Fixed-layout Document）文件中提取文本内容，并将其转换为 Markdown 格式。使用此 skill 处理 .ofd 文档时：提取纯文本内容、转换为包含基本格式（标题、段落、表格）的 Markdown、处理中文版式文档。OFD 是中国国家标准版式文档格式，常用于电子公文、证照等场景。
---

# OfdReader

OFD（Open Fixed-layout Document）文档读取和转换工具。从 OFD 文件中提取内容并转换为 Markdown。

## 快速开始

### 提取纯文本

```bash
python scripts/ofd_to_text.py <ofd文件路径>
```

输出到文件：

```bash
python scripts/ofd_to_text.py <ofd文件路径> output.txt
```

### 转换为 Markdown

```bash
python scripts/ofd_to_markdown.py <ofd文件路径>
```

输出到文件：

```bash
python scripts/ofd_to_markdown.py <ofd文件路径> output.md
```

## 工作流程

1. **验证文件**：确认 OFD 文件存在且格式有效（OFD 本质是 ZIP 压缩包）

2. **提取内容**：
   - 解压 OFD 文件
   - 解析内部 XML 结构
   - 提取 TextCode 和 TextContent 元素

3. **格式转换**：
   - **文本模式**：直接拼接所有文本内容
   - **Markdown 模式**：识别段落、标题和表格，转换为对应 Markdown 语法

4. **输出结果**：打印到控制台或写入文件

## 脚本说明

- `scripts/ofd_to_text.py`：提取纯文本，保留所有文字内容但不处理格式
- `scripts/ofd_to_markdown.py`：转换为 Markdown，保留段落、标题和表格结构
- `scripts/install_dependencies.py`：安装可选依赖（核心功能使用标准库）

## OFD 格式说明

OFD 文件结构：
- 根目录包含 `OFD.xml`（文档清单）
- `Doc_0/` 目录包含文档内容
- 内容以 XML 格式存储，使用 `http://www.ofdspec.org/2016` 命名空间

关键元素：
- `TextCode`：文本内容
- `Paragraph`：段落
- `Table`：表格
- `Row`/`Cell`：表格行和单元格

## 限制和注意事项

1. **格式保真度**：OFD 支持复杂的排版布局，脚本仅提取逻辑内容，无法完全保留视觉效果

2. **表格识别**：基于 XML 结构推断表格，复杂表格可能转换不完整

3. **标题检测**：使用启发式规则（短文本、特定模式），可能误判

4. **编码**：OFD 通常使用 UTF-8，脚本自动处理编码

5. **依赖**：核心脚本使用 Python 标准库（zipfile, xml.etree.ElementTree），无需额外依赖

## 使用示例

提取 OFD 文档文本：

```bash
# 用户询问时
python "C:\Users\zhan\.claude\plugins\skills\OfdReader\scripts\ofd_to_text.py" "document.ofd" "extracted.txt"
```

转换为 Markdown：

```bash
python "C:\Users\zhan\.claude\plugins\skills\OfdReader\scripts\ofd_to_markdown.py" "document.ofd" "document.md"
```

## 故障排除

**错误："文件不是有效的 OFD (ZIP) 格式"**
- 文件可能损坏或不是 OFD 格式
- 检查文件扩展名是否为 .ofd

**错误："OFD 文件不存在"**
- 检查文件路径是否正确
- Windows 路径需要用引号括起来

**提取内容为空**
- OFD 文件可能是扫描版图片（无文本层）
- 尝试用其他工具打开确认是否有可提取的文本

**表格格式混乱**
- 复杂表格可能无法完美转换
- 考虑使用 ofd_to_text.py 提取纯文本后手动整理

## [Additional Markdown]

### references/ofd-format.md

# OFD 文件格式参考

## 概述

OFD（Open Fixed-layout Document）是中国国家标准的版式文档格式（GB/T 33190-2016），类似于 PDF，但采用 XML 和 ZIP 技术。

## 文件结构

```
document.ofd (ZIP 文件)
├── OFD.xml           # 文档清单，描述文档结构
├── Doc_0/            # 文档内容目录
│   ├── Document.xml  # 文档根元素
│   ├── Pages/        # 页面目录
│   │   ├── Page_0/   # 第 1 页内容
│   │   └── Page_1/   # 第 2 页内容
│   └── ...
└── ...
```

## XML 命名空间

标准命名空间：`http://www.ofdspec.org/2016`

## 关键元素

### TextCode
存储文本内容：
```xml
<ofd:TextCode>文本内容</ofd:TextCode>
```

### Paragraph
段落元素，包含格式和文本：
```xml
<ofd:Paragraph>
    <ofd:TextCode>段落文本</ofd:TextCode>
</ofd:Paragraph>
```

### Table
表格结构：
```xml
<ofd:Table>
    <ofd:Row>
        <ofd:Cell>
            <ofd:TextCode>单元格内容</ofd:TextCode>
        </ofd:Cell>
    </ofd:Row>
</ofd:Table>
```

## 应用场景

- 电子公文
- 数字证照
- 电子发票
- 档案存储
- 电子出版

## 与 PDF 的区别

| 特性 | OFD | PDF |
|------|-----|-----|
| 标准来源 | 中国国家标准 | 国际标准 |
| 内部格式 | XML + ZIP | 二进制 |
| 可扩展性 | 高 | 中 |
| 中文支持 | 原生支持 | 依赖字体 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhanjian1972",
  "slug": "ofdreader",
  "displayName": "Ofd Reader skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771340343300,
    "commit": "https://github.com/openclaw/skills/commit/bcb2187b106a4af1820aeb8785a897d9f420d69b"
  },
  "history": []
}
```

### scripts/install_dependencies.py

```python
#!/usr/bin/env python3
"""
安装 OfdReader skill 所需的依赖
"""
import subprocess
import sys


def install_dependencies():
    """安装所需的 Python 包"""
    dependencies = [
        # OFD 处理可能需要的库
        # ofdrw 是一个 OFD 读写库
        "ofdrw>=0.3.0",
    ]

    print("正在安装 OfdReader skill 的依赖...")

    for package in dependencies:
        print(f"安装 {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"  {package} 安装成功")
        except subprocess.CalledProcessError as e:
            print(f"  警告: {package} 安装失败: {e}")
            print("  注意: 核心功能使用标准库，仍可正常使用")

    print("\n依赖安装完成！")


if __name__ == '__main__':
    install_dependencies()
```

### scripts/ofd_to_markdown.py

```python
#!/usr/bin/env python3
"""
OFD 转 Markdown 脚本
将 OFD 文件转换为 Markdown 格式，保留基本格式和表格
"""
import zipfile
import xml.etree.ElementTree as ET
import sys
import os
import re
from pathlib import Path


class OFDToMarkdownConverter:
    """OFD 到 Markdown 转换器"""

    def __init__(self, ofd_path):
        self.ofd_path = ofd_path
        self.namespace = {'ofd': 'http://www.ofdspec.org/2016'}
        self.markdown_lines = []

    def convert(self):
        """执行转换"""
        if not os.path.exists(self.ofd_path):
            raise FileNotFoundError(f"OFD 文件不存在: {self.ofd_path}")

        try:
            with zipfile.ZipFile(self.ofd_path, 'r') as zip_ref:
                file_list = zip_ref.namelist()

                # 查找文档内容文件
                doc_files = [f for f in file_list if f.endswith('.xml') and 'Doc_' in f]

                for doc_file in sorted(doc_files):
                    self._process_document(zip_ref, doc_file)

                return '\n'.join(self.markdown_lines)

        except zipfile.BadZipFile:
            raise ValueError(f"文件不是有效的 OFD (ZIP) 格式: {self.ofd_path}")
        except Exception as e:
            raise RuntimeError(f"解析 OFD 文件时出错: {e}")

    def _process_document(self, zip_ref, doc_file):
        """处理单个文档文件"""
        try:
            with zip_ref.open(doc_file) as f:
                tree = ET.parse(f)
                root = tree.getroot()

                # 处理页面
                for page in root.iter():
                    if page.tag.endswith('Page'):
                        self._process_page(page)

        except Exception:
            pass

    def _process_page(self, page_elem):
        """处理页面元素"""
        # 查找文本块
        text_blocks = list(page_elem.iter())
        current_text = []

        for elem in text_blocks:
            # 处理文本代码
            if elem.tag.endswith('TextCode'):
                if elem.text:
                    text = elem.text.strip()
                    if text:
                        current_text.append(text)

            # 处理表格
            elif elem.tag.endswith('Table'):
                # 先处理之前累积的文本
                if current_text:
                    self.markdown_lines.append(' '.join(current_text))
                    current_text = []

                table_md = self._process_table(elem)
                if table_md:
                    self.markdown_lines.append(table_md)
                    self.markdown_lines.append('')

            # 处理段落（可能是标题）
            elif elem.tag.endswith('Paragraph'):
                para_text = self._extract_paragraph_text(elem)
                if para_text:
                    # 简单的标题检测
                    if self._is_heading(para_text):
                        level = self._detect_heading_level(elem)
                        self.markdown_lines.append(f"{'#' * level} {para_text}")
                        self.markdown_lines.append('')
                    else:
                        self.markdown_lines.append(para_text)
                        self.markdown_lines.append('')

        # 处理剩余的文本
        if current_text:
            self.markdown_lines.append(' '.join(current_text))

    def _extract_paragraph_text(self, para_elem):
        """从段落元素中提取文本"""
        texts = []
        for text_elem in para_elem.iter():
            if text_elem.tag.endswith('TextCode') and text_elem.text:
                texts.append(text_elem.text.strip())
        return ' '.join(texts) if texts else None

    def _is_heading(self, text):
        """判断是否为标题"""
        # 简单的启发式规则
        if not text:
            return False

        # 较短的文本、可能以数字开头（如 1. 第一章）
        if len(text) < 50:
            # 检测常见标题模式
            patterns = [
                r'^第[一二三四五六七八九十\d]+[章节篇]',
                r'^\d+\.\s',
                r'^[一二三四五六七八九十]+[、.]',
            ]
            for pattern in patterns:
                if re.match(pattern, text):
                    return True

        return False

    def _detect_heading_level(self, elem):
        """检测标题级别"""
        # 基于 OFD 结构或属性判断
        # 这里使用简单的默认值
        return 2

    def _process_table(self, table_elem):
        """处理表格元素"""
        rows = []

        # 查找所有行
        for row_elem in table_elem.iter():
            if row_elem.tag.endswith('Row'):
                cells = self._extract_row_cells(row_elem)
                if cells:
                    rows.append(cells)

        if not rows:
            return None

        # 构建 Markdown 表格
        md_lines = []

        # 表头
        if rows:
            header = '| ' + ' | '.join(rows[0]) + ' |'
            md_lines.append(header)

            # 分隔线
            separator = '| ' + ' | '.join(['---'] * len(rows[0])) + ' |'
            md_lines.append(separator)

            # 数据行
            for row in rows[1:]:
                # 确保行与表头列数一致
                while len(row) < len(rows[0]):
                    row.append('')
                row_text = '| ' + ' | '.join(row) + ' |'
                md_lines.append(row_text)

        return '\n'.join(md_lines) if md_lines else None

    def _extract_row_cells(self, row_elem):
        """提取行的所有单元格"""
        cells = []

        for cell_elem in row_elem.iter():
            if cell_elem.tag.endswith('Cell') or cell_elem.tag.endswith('Td'):
                cell_text = self._extract_cell_text(cell_elem)
                cells.append(cell_text)

        return cells

    def _extract_cell_text(self, cell_elem):
        """提取单元格文本"""
        texts = []
        for text_elem in cell_elem.iter():
            if text_elem.tag.endswith('TextCode') and text_elem.text:
                texts.append(text_elem.text.strip())
        return ' '.join(texts) if texts else ''


def main():
    if len(sys.argv) < 2:
        print("用法: python ofd_to_markdown.py <ofd文件路径> [输出md文件路径]")
        sys.exit(1)

    ofd_path = sys.argv[1]

    try:
        converter = OFDToMarkdownConverter(ofd_path)
        markdown = converter.convert()

        if len(sys.argv) >= 3:
            # 输出到文件
            output_path = sys.argv[2]
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown)
            print(f"Markdown 已生成: {output_path}")
        else:
            # 输出到控制台
            print(markdown)

    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/ofd_to_text.py

```python
#!/usr/bin/env python3
"""
OFD 文本提取脚本
从 OFD 文件中提取纯文本内容
"""
import zipfile
import xml.etree.ElementTree as ET
import sys
import os
from pathlib import Path


def extract_text_from_ofd(ofd_path):
    """
    从 OFD 文件中提取文本内容

    Args:
        ofd_path: OFD 文件路径

    Returns:
        提取的文本内容
    """
    if not os.path.exists(ofd_path):
        raise FileNotFoundError(f"OFD 文件不存在: {ofd_path}")

    text_content = []

    try:
        with zipfile.ZipFile(ofd_path, 'r') as zip_ref:
            # 获取所有 XML 文件
            file_list = zip_ref.namelist()

            # OFD 文件结构：根目录有 OFD.xml，内容在 Doc_0/ 下
            # 首先读取 OFD.xml 获取文档结构
            ofd_xml_files = [f for f in file_list if f.endswith('.xml') and 'Doc_' in f]

            for xml_file in ofd_xml_files:
                try:
                    with zip_ref.open(xml_file) as xml_file_obj:
                        tree = ET.parse(xml_file_obj)
                        root = tree.getroot()

                        # OFD 命名空间
                        namespace = {'ofd': 'http://www.ofdspec.org/2016'}

                        # 提取文本内容
                        # 文本可能在 TextCode 字段中
                        for text_elem in root.iter():
                            # 检查 TextCode 元素
                            if text_elem.tag.endswith('TextCode'):
                                if text_elem.text:
                                    text_content.append(text_elem.text)
                            # 检查 TextContent 元素
                            elif text_elem.tag.endswith('TextContent'):
                                if text_elem.text:
                                    text_content.append(text_elem.text)

                except Exception as e:
                    # 某些 XML 文件可能解析失败，跳过
                    continue

    except zipfile.BadZipFile:
        raise ValueError(f"文件不是有效的 OFD (ZIP) 格式: {ofd_path}")
    except Exception as e:
        raise RuntimeError(f"解析 OFD 文件时出错: {e}")

    return '\n'.join(text_content)


def main():
    if len(sys.argv) < 2:
        print("用法: python ofd_to_text.py <ofd文件路径> [输出文件路径]")
        sys.exit(1)

    ofd_path = sys.argv[1]

    try:
        text = extract_text_from_ofd(ofd_path)

        if len(sys.argv) >= 3:
            # 输出到文件
            output_path = sys.argv[2]
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"文本已提取到: {output_path}")
        else:
            # 输出到控制台
            print(text)

    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

