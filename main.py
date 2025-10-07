"""
鼠标左右手快速切换工具
功能：一键切换、系统托盘、快捷键、通知、开机自启动、光标切换
作者：Bob
"""

import ctypes
import sys
import os
import winreg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import pystray
from pystray import MenuItem as item
import keyboard
from plyer import notification
import threading
import time

# 导入光标管理器
try:
    from cursor_manager import CursorManager
    CURSOR_SUPPORT = True
except Exception as e:
    print(f"光标管理器加载失败: {e}")
    CURSOR_SUPPORT = False

class MouseHandSwitcher:
    def __init__(self):
        self.is_left_handed = self.get_current_state()
        self.icon = None
        self.app_name = "鼠标左右手切换"
        self.app_path = sys.executable if getattr(sys, 'frozen', False) else os.path.abspath(__file__)
        
        # 初始化光标管理器
        if CURSOR_SUPPORT:
            self.cursor_manager = CursorManager()
        else:
            self.cursor_manager = None
        
    def get_current_state(self):
        """获取当前鼠标左右手状态"""
        return ctypes.windll.user32.SwapMouseButton(0) != 0
    
    def switch_mouse_buttons(self):
        """切换鼠标左右键"""
        try:
            # 获取当前状态
            current = self.get_current_state()
            # 切换状态
            ctypes.windll.user32.SwapMouseButton(not current)
            self.is_left_handed = not current
            
            # 切换光标
            if self.cursor_manager:
                try:
                    self.cursor_manager.switch_cursor_for_mouse_mode(self.is_left_handed)
                except Exception as e:
                    print(f"光标切换失败: {e}")
            
            # 更新托盘图标
            self.update_icon()
            
            # 显示通知
            self.show_notification()
            
            return True
        except Exception as e:
            print(f"切换失败: {e}")
            return False
    
    def show_notification(self):
        """显示系统通知"""
        try:
            mode = "左手模式" if self.is_left_handed else "右手模式"
            notification.notify(
                title="鼠标模式已切换",
                message=f"当前：{mode}",
                app_name=self.app_name,
                timeout=2
            )
        except Exception as e:
            print(f"通知显示失败: {e}")
    
    def create_icon_image(self):
        """创建托盘图标"""
        # 创建64x64的图标
        size = 64
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 根据当前状态选择颜色
        if self.is_left_handed:
            # 左手模式 - 蓝色
            color = (52, 152, 219, 255)
            text = "L"
        else:
            # 右手模式 - 绿色
            color = (46, 204, 113, 255)
            text = "R"
        
        # 绘制圆形背景
        margin = 4
        draw.ellipse([margin, margin, size-margin, size-margin], fill=color)
        
        # 绘制鼠标形状
        mouse_color = (255, 255, 255, 255)
        mouse_width = size // 3
        mouse_height = size // 2
        mouse_x = (size - mouse_width) // 2
        mouse_y = (size - mouse_height) // 2
        
        # 鼠标主体
        draw.rounded_rectangle(
            [mouse_x, mouse_y, mouse_x + mouse_width, mouse_y + mouse_height],
            radius=8,
            fill=mouse_color
        )
        
        # 鼠标中线
        draw.line(
            [(size // 2, mouse_y + 5), (size // 2, mouse_y + 18)],
            fill=color,
            width=2
        )
        
        # 在下方添加文字标识
        try:
            font = ImageFont.truetype("arial.ttf", 16)
        except:
            font = ImageFont.load_default()
        
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        text_x = (size - text_width) // 2
        text_y = size - text_height - 8
        
        draw.text((text_x, text_y), text, fill=(255, 255, 255, 255), font=font)
        
        return image
    
    def update_icon(self):
        """更新托盘图标"""
        if self.icon:
            self.icon.icon = self.create_icon_image()
            mode = "左手模式" if self.is_left_handed else "右手模式"
            self.icon.title = f"{self.app_name} - {mode}"
    
    def on_clicked(self, icon, item):
        """托盘图标被双击时切换"""
        self.switch_mouse_buttons()
    
    def quit_app(self, icon, item):
        """退出应用"""
        icon.stop()
        os._exit(0)
    
    def check_autostart(self):
        """检查是否设置了开机自启动"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_READ
            )
            try:
                winreg.QueryValueEx(key, self.app_name)
                winreg.CloseKey(key)
                return True
            except WindowsError:
                winreg.CloseKey(key)
                return False
        except:
            return False
    
    def toggle_autostart(self, icon, item):
        """切换开机自启动"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_ALL_ACCESS
            )
            
            if self.check_autostart():
                # 删除自启动
                winreg.DeleteValue(key, self.app_name)
                notification.notify(
                    title="开机自启动",
                    message="已禁用开机自启动",
                    app_name=self.app_name,
                    timeout=2
                )
            else:
                # 添加自启动
                winreg.SetValueEx(
                    key,
                    self.app_name,
                    0,
                    winreg.REG_SZ,
                    f'"{self.app_path}"'
                )
                notification.notify(
                    title="开机自启动",
                    message="已启用开机自启动",
                    app_name=self.app_name,
                    timeout=2
                )
            
            winreg.CloseKey(key)
            # 更新菜单
            self.icon.menu = self.create_menu()
        except Exception as e:
            print(f"设置自启动失败: {e}")
    
    def switch_to_basic_mode(self, icon, item):
        """切换到基础模式（系统光标）"""
        if not self.cursor_manager:
            return
        
        # 先恢复原始光标
        self.cursor_manager.restore_original_scheme()
        
        # 设置为基础模式
        self.cursor_manager.set_mode('system')
        
        # 切换光标（使用系统默认）
        self.cursor_manager.switch_cursor_for_mouse_mode(self.is_left_handed)
        
        notification.notify(
            title="已切换到基础模式",
            message="使用系统默认光标",
            app_name=self.app_name,
            timeout=2
        )
        self.icon.menu = self.create_menu()
    
    def switch_to_advanced_mode(self, icon, item):
        """切换到高级模式（自定义光标）"""
        if not self.cursor_manager:
            return
        
        # 检查是否有自定义光标
        if not self.cursor_manager.has_custom_cursors():
            notification.notify(
                title="提示",
                message="请先将光标文件(.cur)放入cursors文件夹",
                app_name=self.app_name,
                timeout=3
            )
            # 打开cursors文件夹
            cursors_dir = Path(__file__).parent / "cursors"
            cursors_dir.mkdir(exist_ok=True)
            os.startfile(str(cursors_dir))
            return
        
        self.cursor_manager.set_mode('custom')
        self.cursor_manager.switch_cursor_for_mouse_mode(self.is_left_handed)
        
        notification.notify(
            title="已切换到高级模式",
            message="使用自定义精美光标",
            app_name=self.app_name,
            timeout=2
        )
        self.icon.menu = self.create_menu()
    
    def restore_cursors(self, icon, item):
        """恢复原始光标"""
        if self.cursor_manager:
            self.cursor_manager.restore_original_scheme()
            notification.notify(
                title="光标恢复",
                message="已恢复为系统原始光标",
                app_name=self.app_name,
                timeout=2
            )
    
    def open_cursors_folder(self, icon, item):
        """打开cursors文件夹"""
        cursors_dir = Path(__file__).parent / "cursors"
        cursors_dir.mkdir(exist_ok=True)
        os.startfile(str(cursors_dir))
    
    def create_menu(self):
        """创建托盘菜单"""
        autostart_text = "✓ 开机自启动" if self.check_autostart() else "开机自启动"
        
        # 获取当前模式
        current_mode = 'system'
        if self.cursor_manager:
            current_mode = self.cursor_manager.get_current_mode()
        
        menu_items = [
            item(
                '切换左/右手 (Ctrl+Shift+M)',
                self.on_clicked,
                default=True
            ),
            pystray.Menu.SEPARATOR,
        ]
        
        # 光标模式选择（分开两个选项，更清晰）
        if self.cursor_manager:
            menu_items.extend([
                item(
                    '光标模式',
                    pystray.Menu(
                        item(
                            lambda text: "● 基础模式（系统光标）" if current_mode == 'system' else "○ 基础模式（系统光标）",
                            self.switch_to_basic_mode
                        ),
                        item(
                            lambda text: "● 高级模式（自定义光标）" if current_mode == 'custom' else "○ 高级模式（自定义光标）",
                            self.switch_to_advanced_mode
                        ),
                        pystray.Menu.SEPARATOR,
                        item(
                            '📁 打开光标文件夹',
                            self.open_cursors_folder
                        ),
                        item(
                            '🔄 恢复原始光标',
                            self.restore_cursors
                        ),
                    )
                ),
                pystray.Menu.SEPARATOR,
            ])
        
        menu_items.extend([
            item(
                lambda text: autostart_text,
                self.toggle_autostart
            ),
            item(
                '帮助',
                lambda: notification.notify(
                    title=self.app_name,
                    message="快捷键: Ctrl+Shift+M\n双击托盘图标快速切换\n查看README.md获取完整说明",
                    app_name=self.app_name,
                    timeout=3
                )
            ),
            pystray.Menu.SEPARATOR,
            item('退出', self.quit_app)
        ])
        
        return pystray.Menu(*menu_items)
    
    def setup_hotkey(self):
        """设置全局快捷键 Ctrl+Shift+M"""
        try:
            keyboard.add_hotkey('ctrl+shift+m', self.switch_mouse_buttons)
            print("快捷键已设置: Ctrl+Shift+M")
        except Exception as e:
            print(f"设置快捷键失败: {e}")
    
    def run(self):
        """运行应用"""
        # 设置全局快捷键
        self.setup_hotkey()
        
        # 创建系统托盘图标
        mode = "左手模式" if self.is_left_handed else "右手模式"
        self.icon = pystray.Icon(
            self.app_name,
            self.create_icon_image(),
            f"{self.app_name} - {mode}",
            menu=self.create_menu()
        )
        
        # 双击托盘图标切换
        self.icon.on_double_click = self.on_clicked
        
        print(f"{self.app_name}已启动")
        print(f"当前模式: {mode}")
        print("快捷键: Ctrl+Shift+M")
        
        # 运行托盘图标
        self.icon.run()

if __name__ == "__main__":
    try:
        app = MouseHandSwitcher()
        app.run()
    except KeyboardInterrupt:
        print("\n程序已退出")
    except Exception as e:
        print(f"程序错误: {e}")
        input("按回车键退出...")


