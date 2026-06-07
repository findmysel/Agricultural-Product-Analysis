#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
系统安装验证脚本
Verify system installation and configuration
"""

import os
import sys
import json
from pathlib import Path

def print_header(text):
    """打印标题"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80)

def print_success(text):
    """打印成功信息"""
    print(f"✓ {text}")

def print_error(text):
    """打印错误信息"""
    print(f"✗ {text}")

def print_warning(text):
    """打印警告信息"""
    print(f"⚠ {text}")

def check_python_version():
    """检查Python版本"""
    print_header("1. Python版本检查")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python版本过低: {version.major}.{version.minor}")
        print_warning("需要Python 3.8或更高版本")
        return False

def check_required_files():
    """检查必需的文件"""
    print_header("2. 必需文件检查")
    
    required_files = [
        'app.py',
        'config.py',
        'init_db.py',
        'requirements.txt',
        '.env.example',
        'api/routes.py',
        'api/data_routes.py',
        'api/model_routes.py',
        'api/prediction_routes.py',
        'api/dashboard_routes.py',
        'models/database.py',
        'models/ml_models.py',
        'models/timeseries_models.py',
        'models/deep_learning_models.py',
        'data_collection/scraper.py',
        'data_collection/data_loader.py',
        'data_collection/data_cleaner.py',
        'feature_engineering/features.py',
        'feature_engineering/advanced_features.py',
        'services/prediction_service.py',
        'services/cache_service.py',
        'frontend/package.json',
        'frontend/vite.config.js',
        'frontend/index.html',
        'frontend/src/main.js',
        'frontend/src/App.vue',
        'frontend/src/router/index.js',
        'frontend/src/api/index.js',
        'frontend/src/views/Dashboard.vue',
        'frontend/src/views/DataManagement.vue',
        'frontend/src/views/Prediction.vue',
        'frontend/src/views/Analysis.vue',
        'frontend/src/views/Models.vue',
        'frontend/src/views/Settings.vue',
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print_success(f"{file_path}")
        else:
            print_error(f"{file_path} - 缺失")
            missing_files.append(file_path)
    
    return len(missing_files) == 0, missing_files

def check_python_packages():
    """检查Python包"""
    print_header("3. Python包检查")
    
    required_packages = [
        'flask',
        'flask_cors',
        'flask_sqlalchemy',
        'pandas',
        'numpy',
        'scikit-learn',
        'xgboost',
        'lightgbm',
        'tensorflow',
        'torch',
        'statsmodels',
        'prophet',
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print_success(f"{package}")
        except ImportError:
            print_warning(f"{package} - 未安装")
            missing_packages.append(package)
    
    return len(missing_packages) == 0, missing_packages

def check_frontend_packages():
    """检查前端包"""
    print_header("4. 前端包检查")
    
    package_json_path = 'frontend/package.json'
    if os.path.exists(package_json_path):
        with open(package_json_path, 'r', encoding='utf-8') as f:
            package_json = json.load(f)
        
        dependencies = package_json.get('dependencies', {})
        dev_dependencies = package_json.get('devDependencies', {})
        
        all_deps = {**dependencies, **dev_dependencies}
        
        for package, version in all_deps.items():
            print_success(f"{package}: {version}")
        
        return True
    else:
        print_error("package.json 不存在")
        return False

def check_env_file():
    """检查环境配置文件"""
    print_header("5. 环境配置检查")
    
    if os.path.exists('.env'):
        print_success(".env 文件存在")
        return True
    elif os.path.exists('.env.example'):
        print_warning(".env 文件不存在，但存在 .env.example")
        print_warning("请运行: cp .env.example .env")
        return False
    else:
        print_error(".env 和 .env.example 都不存在")
        return False

def check_directories():
    """检查必需的目录"""
    print_header("6. 目录结构检查")
    
    required_dirs = [
        'api',
        'models',
        'data_collection',
        'feature_engineering',
        'services',
        'frontend',
        'frontend/src',
        'frontend/src/views',
        'frontend/src/api',
        'frontend/src/router',
    ]
    
    missing_dirs = []
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print_success(f"{dir_path}/")
        else:
            print_error(f"{dir_path}/ - 缺失")
            missing_dirs.append(dir_path)
    
    return len(missing_dirs) == 0, missing_dirs

def check_documentation():
    """检查文档文件"""
    print_header("7. 文档文件检查")
    
    doc_files = [
        'DEPLOYMENT_CHECKLIST.txt',
        'SYSTEM_ARCHITECTURE.txt',
        'API_GUIDE.txt',
        'COMPLETION_SUMMARY.txt',
        'QUICK_REFERENCE.txt',
    ]
    
    missing_docs = []
    for doc_file in doc_files:
        if os.path.exists(doc_file):
            print_success(f"{doc_file}")
        else:
            print_warning(f"{doc_file} - 缺失")
            missing_docs.append(doc_file)
    
    return len(missing_docs) == 0, missing_docs

def check_scripts():
    """检查脚本文件"""
    print_header("8. 脚本文件检查")
    
    script_files = [
        'run_system.py',
        'quick_start.py',
        'test_system.py',
        'integration_test.py',
        'verify_installation.py',
    ]
    
    missing_scripts = []
    for script_file in script_files:
        if os.path.exists(script_file):
            print_success(f"{script_file}")
        else:
            print_warning(f"{script_file} - 缺失")
            missing_scripts.append(script_file)
    
    return len(missing_scripts) == 0, missing_scripts

def main():
    """主函数"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*78 + "║")
    print("║" + "  京津冀农产品价格预测系统 - 安装验证".center(78) + "║")
    print("║" + "  System Installation Verification".center(78) + "║")
    print("║" + " "*78 + "║")
    print("╚" + "="*78 + "╝")
    
    results = {}
    
    # 检查Python版本
    results['python_version'] = check_python_version()
    
    # 检查必需文件
    files_ok, missing_files = check_required_files()
    results['required_files'] = files_ok
    
    # 检查Python包
    packages_ok, missing_packages = check_python_packages()
    results['python_packages'] = packages_ok
    
    # 检查前端包
    results['frontend_packages'] = check_frontend_packages()
    
    # 检查环境配置
    results['env_file'] = check_env_file()
    
    # 检查目录
    dirs_ok, missing_dirs = check_directories()
    results['directories'] = dirs_ok
    
    # 检查文档
    docs_ok, missing_docs = check_documentation()
    results['documentation'] = docs_ok
    
    # 检查脚本
    scripts_ok, missing_scripts = check_scripts()
    results['scripts'] = scripts_ok
    
    # 总结
    print_header("验证总结 (Verification Summary)")
    
    all_ok = all(results.values())
    
    for check_name, result in results.items():
        if result:
            print_success(f"{check_name}")
        else:
            print_error(f"{check_name}")
    
    print("\n")
    
    if all_ok:
        print("✓ 所有检查通过！系统已准备好使用。")
        print("✓ All checks passed! System is ready to use.")
        print("\n下一步:")
        print("1. 运行: python quick_start.py")
        print("2. 或运行: python run_system.py")
        print("3. 访问: http://localhost:5173")
        return 0
    else:
        print("✗ 某些检查失败。请解决以下问题:")
        print("✗ Some checks failed. Please fix the following issues:")
        
        if missing_files:
            print(f"\n缺失的文件 ({len(missing_files)}):")
            for f in missing_files:
                print(f"  - {f}")
        
        if missing_packages:
            print(f"\n缺失的Python包 ({len(missing_packages)}):")
            for p in missing_packages:
                print(f"  - {p}")
            print("\n运行: pip install -r requirements.txt")
        
        if missing_dirs:
            print(f"\n缺失的目录 ({len(missing_dirs)}):")
            for d in missing_dirs:
                print(f"  - {d}")
        
        if missing_docs:
            print(f"\n缺失的文档 ({len(missing_docs)}):")
            for d in missing_docs:
                print(f"  - {d}")
        
        if missing_scripts:
            print(f"\n缺失的脚本 ({len(missing_scripts)}):")
            for s in missing_scripts:
                print(f"  - {s}")
        
        return 1

if __name__ == '__main__':
    sys.exit(main())

