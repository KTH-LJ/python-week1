import hmac
import hashlib
import os

class SecureBootComponent:
    def __init__(self, name, key):
        self.name = name
        self.key = key  # HMAC 密钥
        self.is_verified = False
        self.memory = {}  # 模拟受保护内存

    def generate_hmac(self, data):
        """生成数据的 HMAC - SHA256"""
        return hmac.new(self.key, data, hashlib.sha256).digest()

    def verify_hmac(self, data, received_hmac):
        """验证 HMAC 是否匹配"""
        expected_hmac = self.generate_hmac(data)
        self.is_verified = hmac.compare_digest(expected_hmac, received_hmac)
        return self.is_verified

    def load_microcode(self, microcode, microcode_hmac):
        """加载并验证微代码"""
        if self.verify_hmac(microcode, microcode_hmac):
            print(f"[{self.name}] Microcode verified successfully.")
            # 模拟受保护内存写入（仅验证后可写）
            self.memory["microcode"] = microcode
            return True
        else:
            print(f"[{self.name}] Microcode verification failed!")
            return False

    def execute_microcode(self):
        """执行微代码（仅验证后可执行）"""
        if self.is_verified and "microcode" in self.memory:
            print(f"[{self.name}] Executing verified microcode...")
            # 这里简化为打印微代码前 20 个字符（模拟执行）
            print(f"Microcode snippet: {self.memory['microcode'][:20]}...")
            return True
        else:
            print(f"[{self.name}] Cannot execute unverified microcode.")
            return False

    def read_protected_memory(self, address, is_verified):
        """读取受保护内存（仅验证后可读取）"""
        if is_verified and address in self.memory:
            return self.memory[address]
        else:
            print(f"[{self.name}] Unauthorized access to protected memory at {address}!")
            return None

class SecureBootPipeline:
    def __init__(self, root_key):
        # 模拟启动流程的不同阶段组件
        self.root_component = SecureBootComponent("Root", root_key)
        self.bootloader_component = SecureBootComponent("Bootloader", os.urandom(32))  # 随机生成 Bootloader 密钥
        self.kernel_component = SecureBootComponent("Kernel", os.urandom(32))  # 随机生成 Kernel 密钥

    def boot(self, root_microcode, bootloader_microcode, kernel_microcode):
        """执行完整安全启动流程"""
        print("=== Starting Secure Boot Pipeline ===")
        
        # 1. 验证并加载 Root 微代码
        root_hmac = self.root_component.generate_hmac(root_microcode)
        if not self.root_component.load_microcode(root_microcode, root_hmac):
            return False
        
        # 2. 验证并加载 Bootloader 微代码（使用 Root 组件的密钥生成 HMAC）
        bootloader_hmac = self.root_component.generate_hmac(bootloader_microcode)
        if not self.bootloader_component.load_microcode(bootloader_microcode, bootloader_hmac):
            return False
        
        # 3. 验证并加载 Kernel 微代码（使用 Bootloader 组件的密钥生成 HMAC）
        kernel_hmac = self.bootloader_component.generate_hmac(kernel_microcode)
        if not self.kernel_component.load_microcode(kernel_microcode, kernel_hmac):
            return False
        
        # 4. 执行各阶段微代码
        self.root_component.execute_microcode()
        self.bootloader_component.execute_microcode()
        self.kernel_component.execute_microcode()
        
        print("=== Secure Boot Pipeline Completed Successfully ===")
        return True