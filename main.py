#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RM-01 CFe-Checker 检查工具
"""

import os
import sys
import subprocess
from typing import Optional, List, Dict, Tuple


def get_mount_point(device: str) -> Optional[str]:
    """获取设备的挂载点"""
    try:
        result = subprocess.run(['findmnt', '-n', '-o', 'TARGET', device], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    
    # 尝试从/proc/mounts读取
    try:
        with open('/proc/mounts', 'r') as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 2 and parts[0] == device:
                    return parts[1]
    except:
        pass
    
    return None


def find_models_partition() -> Optional[str]:
    """在 /dev 下扫描标签为 rm01models 的分区"""
    target_labels = {'rm01models'}
    
    try:
        result = subprocess.run(
            ['lsblk', '-nrpo', 'NAME,TYPE,LABEL'],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            for line in result.stdout.splitlines():
                if not line.strip():
                    continue
                parts = line.split(None, 2)
                if len(parts) < 2:
                    continue
                name, dev_type = parts[0], parts[1]
                label = parts[2].strip() if len(parts) == 3 else ''
                if dev_type == 'part' and label in target_labels:
                    return name
    except Exception as e:
        print(f"警告: 使用 lsblk 扫描设备失败: {e}")
    
    return None


def scan_models_in_directory(directory: str) -> List[str]:
    """扫描指定目录下的模型文件夹名称"""
    models = []
    if not os.path.exists(directory):
        return models
    
    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isdir(item_path):
                models.append(item)
    except Exception as e:
        print(f"警告: 扫描目录 {directory} 时出错: {e}")
    
    return sorted(models)


def main():
    """主函数"""
    # 显示Logo
    print("\n")
    print("    ██████╗ ███╗   ███╗██╗███╗   ██╗████████╗███████╗")
    print("    ██╔══██╗████╗ ████║██║████╗  ██║╚══██╔══╝██╔════╝")
    print("    ██████╔╝██╔████╔██║██║██╔██╗ ██║   ██║   █████╗  ")
    print("    ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║   ██║   ██╔══╝  ")
    print("    ██║  ██║██║ ╚═╝ ██║██║██║ ╚████║   ██║   ███████╗")
    print("    ╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝")
    print("")
    print("\n" + "-"*50)
    print("RM-01 CFe-Checker 检查工具")
    print("RM-01 CFe-Checker Tool")
    print("-"*50)
    
    # 提示用户按回车键开始检查
    print("\n按回车键开始检查...")
    input()
    
    # 查找 rm01models 分区
    models_device = find_models_partition()
    if not models_device:
        print("\n错误: 未找到 rm01models 分区")
        print("请确保存储卡已正确插入并包含 rm01models 分区标签")
        print("\n按回车键退出...")
        input()
        return
    
    print(f"\n找到 rm01models 分区: {models_device}")
    
    # 获取models分区挂载点
    models_mount = get_mount_point(models_device)
    
    if not models_mount:
        print(f"\n错误: {models_device} 未挂载")
        print("请先挂载该分区")
        print("\n按回车键退出...")
        input()
        return
    
    print(f"models分区挂载点: {models_mount}")
    
    # 扫描模型文件夹
    print("\n" + "="*50)
    print("正在扫描模型文件夹...")
    print("="*50)
    
    # 扫描 llm 模型
    llm_path = os.path.join(models_mount, 'dev', 'llm')
    llm_models = scan_models_in_directory(llm_path)
    
    # 扫描 embedding 模型
    embedding_path = os.path.join(models_mount, 'dev', 'embedding')
    embedding_models = scan_models_in_directory(embedding_path)
    
    # 扫描 reranker 模型
    reranker_path = os.path.join(models_mount, 'dev', 'reranker')
    reranker_models = scan_models_in_directory(reranker_path)
    
    # 打印模型列表
    print("\n=== LLM 模型 ===")
    if llm_models:
        for model in llm_models:
            print(f"  - {model}")
    else:
        print("  (无)")
    
    print("\n=== Embedding 模型 ===")
    if embedding_models:
        for model in embedding_models:
            print(f"  - {model}")
    else:
        print("  (无)")
    
    print("\n=== Reranker 模型 ===")
    if reranker_models:
        for model in reranker_models:
            print(f"  - {model}")
    else:
        print("  (无)")
    
    print("\n" + "="*50)
    print("检查完成！")
    print("="*50)
    print("\n按回车键退出...")
    input()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序已中断")
        sys.exit(0)
    except Exception as e:
        print(f"\n发生错误: {e}")
        import traceback
        traceback.print_exc()
        print("\n按回车键退出...")
        input()
        sys.exit(1)

