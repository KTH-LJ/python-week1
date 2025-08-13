import pytest
from secure_boot_model import SecureBootComponent, SecureBootPipeline
import os

# 测试用密钥和微代码
TEST_ROOT_KEY = b"test_root_key_1234567890"
VALID_ROOT_MICROCODE = b"valid_root_microcode"
VALID_BOOTLOADER_MICROCODE = b"valid_bootloader_microcode"
VALID_KERNEL_MICROCODE = b"valid_kernel_microcode"
INVALID_MICROCODE = b"invalid_microcode"

def test_secure_boot_component_hmac():
    """测试 HMAC 生成与验证"""
    component = SecureBootComponent("Test", TEST_ROOT_KEY)
    hmac = component.generate_hmac(VALID_ROOT_MICROCODE)
    assert component.verify_hmac(VALID_ROOT_MICROCODE, hmac) is True
    assert component.verify_hmac(INVALID_MICROCODE, hmac) is False

def test_secure_boot_component_memory_access():
    """测试受保护内存访问"""
    component = SecureBootComponent("Test", TEST_ROOT_KEY)
    component.is_verified = True
    component.memory["test_addr"] = b"secret_data"
    
    # 验证后可读取
    assert component.read_protected_memory("test_addr", True) == b"secret_data"
    # 未验证不可读取
    assert component.read_protected_memory("test_addr", False) is None

def test_secure_boot_pipeline_valid():
    """测试完整启动流程（有效微代码）"""
    pipeline = SecureBootPipeline(TEST_ROOT_KEY)
    assert pipeline.boot(
        VALID_ROOT_MICROCODE,
        VALID_BOOTLOADER_MICROCODE,
        VALID_KERNEL_MICROCODE
    ) is True

def test_secure_boot_pipeline_invalid_root():
    """测试 Root 微代码无效的情况"""
    pipeline = SecureBootPipeline(TEST_ROOT_KEY)
    assert pipeline.boot(
        INVALID_MICROCODE,
        VALID_BOOTLOADER_MICROCODE,
        VALID_KERNEL_MICROCODE
    ) is False