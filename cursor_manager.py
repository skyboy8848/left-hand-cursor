"""
鼠标光标管理模块
支持系统方案切换和自定义光标安装
"""

import ctypes
import winreg
import os
from pathlib import Path
import shutil
import json
import tempfile
import struct
from PIL import Image, ImageDraw

class CursorManager:
    """光标管理器"""
    
    # Windows光标注册表路径
    CURSOR_REG_PATH = r"Control Panel\Cursors"
    
    # 光标类型映射
    CURSOR_TYPES = {
        'Arrow': 'Arrow',              # 普通箭头
        'Help': 'Help',                # 帮助选择
        'AppStarting': 'AppStarting',  # 后台工作
        'Wait': 'Wait',                # 忙碌
        'Crosshair': 'Crosshair',      # 精确选择
        'IBeam': 'IBeam',              # 文本选择
        'NWPen': 'NWPen',              # 手写
        'No': 'No',                    # 不可用
        'SizeNS': 'SizeNS',            # 垂直调整
        'SizeWE': 'SizeWE',            # 水平调整
        'SizeNWSE': 'SizeNWSE',        # 对角线调整1
        'SizeNESW': 'SizeNESW',        # 对角线调整2
        'SizeAll': 'SizeAll',          # 移动
        'UpArrow': 'UpArrow',          # 备用选择
        'Hand': 'Hand',                # 链接选择
    }
    
    def __init__(self):
        self.app_dir = Path(__file__).parent
        self.cursors_dir = self.app_dir / "cursors"
        self.cursors_dir.mkdir(exist_ok=True)
        
        self.config_file = self.app_dir / "cursor_config.json"
        self.config = self.load_config()
        
        # 临时文件路径（用于基础模式的左手光标）
        self.temp_left_cursor = Path(tempfile.gettempdir()) / "mouse_switcher_left.cur"
        
        # 保存原始光标方案
        if not self.config.get('original_scheme_saved'):
            self.save_original_scheme()
    
    def load_config(self):
        """加载配置"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return {
            'mode': 'system',  # system 或 custom
            'original_scheme_saved': False,
            'original_scheme': {}
        }
    
    def save_config(self):
        """保存配置"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def get_current_mode(self):
        """获取当前使用模式"""
        return self.config.get('mode', 'system')
    
    def set_mode(self, mode):
        """设置使用模式"""
        self.config['mode'] = mode
        self.save_config()
    
    def save_original_scheme(self):
        """保存原始光标方案"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                self.CURSOR_REG_PATH,
                0,
                winreg.KEY_READ
            )
            
            original = {}
            for cursor_name in self.CURSOR_TYPES.keys():
                try:
                    value, _ = winreg.QueryValueEx(key, cursor_name)
                    original[cursor_name] = value
                except:
                    original[cursor_name] = ''
            
            winreg.CloseKey(key)
            
            self.config['original_scheme'] = original
            self.config['original_scheme_saved'] = True
            self.save_config()
            
            return True
        except Exception as e:
            print(f"保存原始方案失败: {e}")
            return False
    
    def restore_original_scheme(self):
        """恢复原始光标方案"""
        if not self.config.get('original_scheme_saved'):
            return False
        
        try:
            original = self.config.get('original_scheme', {})
            self.apply_cursor_scheme(original)
            return True
        except Exception as e:
            print(f"恢复原始方案失败: {e}")
            return False
    
    def apply_cursor_scheme(self, scheme_dict):
        """应用光标方案"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                self.CURSOR_REG_PATH,
                0,
                winreg.KEY_SET_VALUE
            )
            
            for cursor_name, cursor_path in scheme_dict.items():
                if cursor_name in self.CURSOR_TYPES:
                    try:
                        winreg.SetValueEx(
                            key,
                            cursor_name,
                            0,
                            winreg.REG_EXPAND_SZ,
                            cursor_path
                        )
                    except:
                        pass
            
            winreg.CloseKey(key)
            
            # 刷新系统光标
            self.refresh_system_cursors()
            return True
            
        except Exception as e:
            print(f"应用光标方案失败: {e}")
            return False
    
    def refresh_system_cursors(self):
        """刷新系统光标显示"""
        try:
            # 通知系统光标已改变
            SPI_SETCURSORS = 0x0057
            ctypes.windll.user32.SystemParametersInfoW(
                SPI_SETCURSORS,
                0,
                None,
                0
            )
        except Exception as e:
            print(f"刷新光标失败: {e}")
    
    def switch_cursor_for_mouse_mode(self, is_left_handed):
        """根据鼠标模式切换光标"""
        mode = self.get_current_mode()
        
        if mode == 'system':
            # 使用系统方案：简单镜像主箭头
            return self.switch_system_cursor(is_left_handed)
        else:
            # 使用自定义光标
            return self.switch_custom_cursor(is_left_handed)
    
    def find_cursor_file(self, is_left_handed):
        """
        智能查找光标文件（支持任意命名）
        is_left_handed: True查找左手光标, False查找右手光标
        """
        if is_left_handed:
            # 左手光标查找优先级
            patterns = [
                # 优先级1: 常见命名
                "左手.cur", "左.cur", "zuoshou.cur", "left.cur",
                # 优先级2: 简写
                "L.cur", "l.cur", "左手鼠标.cur",
                # 优先级3: 英文变体
                "left_hand.cur", "left_arrow.cur", "lefthand.cur"
            ]
        else:
            # 右手光标查找优先级
            patterns = [
                "右手.cur", "右.cur", "youshou.cur", "right.cur",
                "R.cur", "r.cur", "右手鼠标.cur",
                "right_hand.cur", "right_arrow.cur", "righthand.cur"
            ]
        
        # 1. 按优先级精确匹配
        for pattern in patterns:
            cursor_file = self.cursors_dir / pattern
            if cursor_file.exists():
                print(f"找到光标: {cursor_file.name}")
                return cursor_file
        
        # 2. 模糊匹配（包含关键字）
        if not self.cursors_dir.exists():
            return None
            
        keywords = ["左", "left", "l"] if is_left_handed else ["右", "right", "r"]
        
        for file in self.cursors_dir.glob("*.cur"):
            filename_lower = file.name.lower()
            for keyword in keywords:
                if keyword in filename_lower:
                    print(f"智能匹配到光标: {file.name}")
                    return file
        
        print(f"未找到{'左手' if is_left_handed else '右手'}光标")
        print(f"已搜索文件夹: {self.cursors_dir}")
        if self.cursors_dir.exists():
            files = list(self.cursors_dir.glob("*.cur"))
            if files:
                print(f"找到的.cur文件: {[f.name for f in files]}")
            else:
                print("文件夹中没有.cur文件")
        
        return None
    
    def get_basic_left_cursor(self):
        """
        获取基础模式的左手光标
        直接使用cursors/left.cur
        """
        # 直接使用cursors文件夹下的left.cur
        left_cursor = self.cursors_dir / "left.cur"
        
        if left_cursor.exists():
            print(f"基础模式: 使用 {left_cursor.name}")
            return left_cursor
        else:
            print("基础模式: 未找到left.cur，使用系统原始光标")
            return None
    
    def _save_as_cur(self, image, hotspot, output_path):
        """将PIL Image保存为.cur格式"""
        width, height = image.size
        
        # CUR文件头
        header = struct.pack('<HHH', 0, 2, 1)  # reserved, type(2=cursor), count
        
        # ICONDIRENTRY
        direntry = struct.pack('<BBBBHHLL',
            width, height, 0, 0,  # width, height, colors, reserved
            hotspot[0], hotspot[1],  # hotspot x, y
            40 + width * height * 4,  # bytes in resource
            22  # offset to image data
        )
        
        # BITMAPINFOHEADER
        bitmapinfo = struct.pack('<LLLHHLLLLLL',
            40, width, height * 2, 1, 32, 0,
            width * height * 4, 0, 0, 0, 0
        )
        
        # 图像数据（从下到上）
        pixels = []
        for y in range(height - 1, -1, -1):
            for x in range(width):
                r, g, b, a = image.getpixel((x, y))
                pixels.append(struct.pack('BBBB', b, g, r, a))
        
        pixel_data = b''.join(pixels)
        and_mask = b'\x00' * (width * height // 8)
        
        # 写入文件
        with open(output_path, 'wb') as f:
            f.write(header)
            f.write(direntry)
            f.write(bitmapinfo)
            f.write(pixel_data)
            f.write(and_mask)
        
        return output_path
    
    def switch_system_cursor(self, is_left_handed):
        """
        系统方案切换（基础模式）
        右手：使用系统原始光标
        左手：使用cursors/left.cur
        """
        try:
            if is_left_handed:
                # 左手模式：使用cursors/left.cur
                left_cursor_path = self.get_basic_left_cursor()
                
                if left_cursor_path and left_cursor_path.exists():
                    # 应用左手光标
                    key = winreg.OpenKey(
                        winreg.HKEY_CURRENT_USER,
                        self.CURSOR_REG_PATH,
                        0,
                        winreg.KEY_SET_VALUE
                    )
                    winreg.SetValueEx(key, 'Arrow', 0, winreg.REG_EXPAND_SZ, str(left_cursor_path))
                    winreg.CloseKey(key)
                    
                    self.refresh_system_cursors()
                    return True
                else:
                    # 没有left.cur，使用原始光标
                    self.restore_original_scheme()
                    return True
            else:
                # 右手模式：恢复系统原始光标
                print(f"基础模式: 恢复系统原始光标")
                self.restore_original_scheme()
                return True
            
        except Exception as e:
            print(f"基础模式切换失败: {e}")
            return False
    
    def switch_custom_cursor(self, is_left_handed):
        """
        自定义光标切换（高级模式）
        支持完整光标集或单一光标
        """
        try:
            # 1. 尝试查找主光标（任意命名）
            main_cursor = self.find_cursor_file(is_left_handed)
            
            if main_cursor and main_cursor.exists():
                # 只替换主箭头（简化模式）
                scheme = {'Arrow': str(main_cursor)}
                self.apply_cursor_scheme(scheme)
                print(f"高级模式: 已应用自定义光标 - {main_cursor.name}")
                return True
            
            # 2. 如果没找到单文件，尝试查找完整光标集（向后兼容）
            cursor_set = "left" if is_left_handed else "right"
            scheme = {}
            for cursor_type in ['Arrow', 'Hand', 'IBeam', 'Wait', 'Crosshair']:
                cursor_file = self.cursors_dir / f"{cursor_set}_{cursor_type.lower()}.cur"
                if cursor_file.exists():
                    scheme[cursor_type] = str(cursor_file)
            
            if scheme:
                self.apply_cursor_scheme(scheme)
                print(f"高级模式: 已应用完整光标集 - {cursor_set}")
                return True
            else:
                print(f"高级模式: 未找到{'左手' if is_left_handed else '右手'}光标文件")
                print(f"查找目录: {self.cursors_dir}")
                print("提示: 文件名需要包含'左'/'left'或'右'/'right'关键字")
                return False
                
        except Exception as e:
            print(f"自定义光标切换失败: {e}")
            return False
    
    def has_custom_cursors(self):
        """检查是否有自定义光标（支持任意命名）"""
        # 尝试查找左手和右手光标
        left_cursor = self.find_cursor_file(is_left_handed=True)
        right_cursor = self.find_cursor_file(is_left_handed=False)
        
        # 只要有一个就算有自定义光标
        return (left_cursor is not None) or (right_cursor is not None)
    
    def install_custom_cursors(self):
        """安装自定义光标（从生成器生成）"""
        # 这个方法会在cursor_generator.py中调用
        pass

if __name__ == "__main__":
    # 测试
    manager = CursorManager()
    print(f"当前模式: {manager.get_current_mode()}")
    print(f"有自定义光标: {manager.has_custom_cursors()}")

