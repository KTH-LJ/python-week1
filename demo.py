from secure_boot_model import SecureBootPipeline
import os

# 生成根密钥和测试用微代码
ROOT_KEY = os.urandom(32)  # 随机根密钥
VALID_ROOT_MICROCODE = b"root_microcode_valid_123"
VALID_BOOTLOADER_MICROCODE = b"bootloader_microcode_valid_456"
VALID_KERNEL_MICROCODE = b"kernel_microcode_valid_789"
INVALID_ROOT_MICROCODE = b"root_microcode_invalid_abc"

# 演示 1：有效启动流程
print("--- Demo 1: Valid Secure Boot ---")
valid_pipeline = SecureBootPipeline(ROOT_KEY)
valid_pipeline.boot(
    VALID_ROOT_MICROCODE,
    VALID_BOOTLOADER_MICROCODE,
    VALID_KERNEL_MICROCODE
)

# 演示 2：无效 Root 微代码的启动流程
print("\n--- Demo 2: Invalid Root Microcode ---")
invalid_pipeline = SecureBootPipeline(ROOT_KEY)
invalid_pipeline.boot(
    INVALID_ROOT_MICROCODE,
    VALID_BOOTLOADER_MICROCODE,
    VALID_KERNEL_MICROCODE
)