---
name: aliyun-oss-upload
description: 阿里云 OSS 文件上传工具，支持上传文件到阿里云对象存储并生成临时访问链接。使用场景：将本地文件上传到 OSS 并获得可分享的临时 URL。需要配置 ALIYUN_OSS_ACCESS_KEY_ID、ALIYUN_OSS_ACCESS_KEY_SECRET、ALIYUN_OSS_ENDPOINT、ALIYUN_OSS_BUCKET 环境变量。
---

# 阿里云 OSS 文件上传

这个技能提供阿里云 OSS（对象存储服务）的文件上传功能，支持生成带签名的临时访问链接。

## 快速开始

### 1. 配置环境变量

使用前必须配置以下环境变量（详见 [references/config.md](references/config.md)）：

```bash
export ALIYUN_OSS_ACCESS_KEY_ID="your-access-key-id"
export ALIYUN_OSS_ACCESS_KEY_SECRET="your-access-key-secret"
export ALIYUN_OSS_ENDPOINT="https://oss-cn-hangzhou.aliyuncs.com"
export ALIYUN_OSS_BUCKET="your-bucket-name"
```

### 2. 安装依赖

```bash
pip install oss2
```

## 使用方法

### 上传文件

```bash
python scripts/oss-upload.py upload --file /path/to/local/file.txt
```

可选参数：
- `--key`：指定 OSS 中的文件名（默认使用本地文件名）
- `--expire`：链接有效期（秒，默认 3600）

示例：
```bash
# 上传到指定路径
python scripts/oss-upload.py upload --file photo.jpg --key images/photo.jpg --expire 7200
```

### 生成临时访问链接

```bash
python scripts/oss-upload.py url --key images/photo.jpg --expire 3600
```

## 工作流程

1. 用户请求上传文件时：
   - 确认本地文件路径
   - 运行上传脚本
   - 返回上传结果和临时访问链接

2. 用户已有 OSS 文件需要访问链接时：
   - 运行 url 命令生成签名链接
   - 返回临时访问 URL

## 注意事项

- 临时链接有效期默认 1 小时，可根据需求调整
- Bucket 建议设置为私有，通过签名链接安全访问
- 上传大文件时脚本会自动处理，无需额外配置

## [Additional Markdown]

### references/config.md

# 阿里云 OSS 配置指南

## 环境变量配置

在使用 OSS 上传功能前，需要设置以下环境变量：

| 环境变量 | 说明 | 示例 |
|---------|------|------|
| `ALIYUN_OSS_ACCESS_KEY_ID` | 阿里云 AccessKey ID | `LTAI5t8Z3y8Y7Z7Z7Z7Z7Z7Z` |
| `ALIYUN_OSS_ACCESS_KEY_SECRET` | 阿里云 AccessKey Secret | `your-secret-key` |
| `ALIYUN_OSS_ENDPOINT` | OSS 地域 Endpoint | `https://oss-cn-hangzhou.aliyuncs.com` |
| `ALIYUN_OSS_BUCKET` | 存储空间名称 | `my-bucket-name` |

## 获取 AccessKey

1. 登录 [阿里云控制台](https://www.aliyun.com/)
2. 进入 **AccessKey 管理** 页面
3. 创建或使用现有的 AccessKey
4. **注意**：AccessKey Secret 只在创建时显示一次，请妥善保存

## 常用 Endpoint

| 地域 | Endpoint |
|------|----------|
| 华东1（杭州） | `https://oss-cn-hangzhou.aliyuncs.com` |
| 华东2（上海） | `https://oss-cn-shanghai.aliyuncs.com` |
| 华北1（青岛） | `https://oss-cn-qingdao.aliyuncs.com` |
| 华北2（北京） | `https://oss-cn-beijing.aliyuncs.com` |
| 华南1（深圳） | `https://oss-cn-shenzhen.aliyuncs.com` |

完整列表参见：[OSS 地域和访问域名](https://help.aliyun.com/document_detail/31837.html)

## 设置环境变量

### Linux/macOS
```bash
export ALIYUN_OSS_ACCESS_KEY_ID="your-access-key-id"
export ALIYUN_OSS_ACCESS_KEY_SECRET="your-access-key-secret"
export ALIYUN_OSS_ENDPOINT="https://oss-cn-hangzhou.aliyuncs.com"
export ALIYUN_OSS_BUCKET="your-bucket-name"
```

### Windows (PowerShell)
```powershell
$env:ALIYUN_OSS_ACCESS_KEY_ID="your-access-key-id"
$env:ALIYUN_OSS_ACCESS_KEY_SECRET="your-access-key-secret"
$env:ALIYUN_OSS_ENDPOINT="https://oss-cn-hangzhou.aliyuncs.com"
$env:ALIYUN_OSS_BUCKET="your-bucket-name"
```

### 永久配置（推荐）

将上述 export 命令添加到 `~/.bashrc` 或 `~/.zshrc` 文件中。

## Bucket 权限设置

确保你的 Bucket 设置为 **私有**（推荐），通过生成的临时链接访问文件：

1. 进入 OSS 控制台
2. 选择你的 Bucket
3. 进入 **权限控制** → **Bucket ACL**
4. 选择 **私有**

## 依赖安装

```bash
pip install oss2
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chengjiaxiongkf",
  "slug": "aliyun-oss-upload",
  "displayName": "aliyun-oss-upload",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770001772623,
    "commit": "https://github.com/clawdbot/skills/commit/f23c8689910090241b628d6fa66b139440809017"
  },
  "history": []
}
```

### scripts/oss-upload.py

```python
#!/usr/bin/env python3
"""
阿里云 OSS 文件上传脚本
支持：上传文件、生成临时访问链接
"""
import os
import sys
import argparse
import mimetypes
from datetime import datetime, timedelta

try:
    import oss2
except ImportError:
    print("Error: oss2 library not installed. Run: pip install oss2")
    sys.exit(1)


def get_env_or_raise(var_name):
    """获取环境变量，如果不存在则报错"""
    value = os.environ.get(var_name)
    if not value:
        raise ValueError(f"环境变量 {var_name} 未设置")
    return value


def get_oss_bucket():
    """从环境变量获取 OSS 配置并创建 bucket 实例"""
    access_key_id = get_env_or_raise('ALIYUN_OSS_ACCESS_KEY_ID')
    access_key_secret = get_env_or_raise('ALIYUN_OSS_ACCESS_KEY_SECRET')
    endpoint = get_env_or_raise('ALIYUN_OSS_ENDPOINT')
    bucket_name = get_env_or_raise('ALIYUN_OSS_BUCKET')
    
    auth = oss2.Auth(access_key_id, access_key_secret)
    bucket = oss2.Bucket(auth, endpoint, bucket_name)
    return bucket


def upload_file(local_path, oss_key=None, headers=None):
    """
    上传文件到 OSS
    
    Args:
        local_path: 本地文件路径
        oss_key: OSS 中的对象名称（可选，默认使用文件名）
        headers: 自定义请求头（可选）
    
    Returns:
        上传后的 OSS key
    """
    bucket = get_oss_bucket()
    
    if not os.path.exists(local_path):
        raise FileNotFoundError(f"文件不存在: {local_path}")
    
    # 如果没有指定 oss_key，使用文件名
    if not oss_key:
        oss_key = os.path.basename(local_path)
    
    # 自动检测 Content-Type
    content_type, _ = mimetypes.guess_type(local_path)
    if content_type:
        # 对于文本类文件，添加 charset=utf-8
        if content_type.startswith('text/') or content_type in ['application/json', 'application/javascript', 'application/xml']:
            content_type = f"{content_type};charset=utf-8"
        if not headers:
            headers = {'Content-Type': content_type}
        else:
            headers.setdefault('Content-Type', content_type)
    
    # 上传文件
    if headers:
        bucket.put_object_from_file(oss_key, local_path, headers=headers)
    else:
        bucket.put_object_from_file(oss_key, local_path)
    
    return oss_key


def generate_signed_url(oss_key, expire_seconds=3600):
    """
    生成带签名的临时访问链接
    
    Args:
        oss_key: OSS 对象名称
        expire_seconds: 链接有效期（秒），默认 1 小时
    
    Returns:
        临时访问 URL
    """
    bucket = get_oss_bucket()
    
    # 检查对象是否存在
    if not bucket.object_exists(oss_key):
        raise FileNotFoundError(f"OSS 对象不存在: {oss_key}")
    
    # 生成签名 URL
    url = bucket.sign_url('GET', oss_key, expire_seconds)
    return url


def main():
    parser = argparse.ArgumentParser(description='阿里云 OSS 文件上传工具')
    parser.add_argument('command', choices=['upload', 'url'], help='操作命令')
    parser.add_argument('--file', '-f', help='本地文件路径（upload 命令必需）')
    parser.add_argument('--key', '-k', help='OSS 对象名称（可选，默认使用文件名）')
    parser.add_argument('--expire', '-e', type=int, default=3600, 
                        help='链接有效期（秒），默认 3600 秒（1小时）')
    
    args = parser.parse_args()
    
    try:
        if args.command == 'upload':
            if not args.file:
                print("Error: upload 命令需要 --file 参数")
                sys.exit(1)
            
            oss_key = upload_file(args.file, args.key)
            print(f"上传成功: {oss_key}")
            
            # 自动生成临时访问链接
            url = generate_signed_url(oss_key, args.expire)
            print(f"临时访问链接（{args.expire}秒后过期）:")
            print(url)
            
        elif args.command == 'url':
            if not args.key:
                print("Error: url 命令需要 --key 参数")
                sys.exit(1)
            
            url = generate_signed_url(args.key, args.expire)
            print(f"临时访问链接（{args.expire}秒后过期）:")
            print(url)
            
    except ValueError as e:
        print(f"配置错误: {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"文件错误: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"操作失败: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

