"""
光标生成器
生成精美的左右手鼠标光标文件
"""

from PIL import Image, ImageDraw
import struct
from pathlib import Path

class CursorGenerator:
    """光标生成器"""
    
    def __init__(self, output_dir="cursors"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def create_arrow_cursor(self, is_left=False, color_scheme='default'):
        """
        创建箭头光标
        is_left: True=左箭头, False=右箭头
        color_scheme: 颜色方案 (default, blue, green)
        """
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 选择颜色方案
        if color_scheme == 'blue':
            main_color = (52, 152, 219, 255)
            border_color = (41, 128, 185, 255)
        elif color_scheme == 'green':
            main_color = (46, 204, 113, 255)
            border_color = (39, 174, 96, 255)
        else:
            main_color = (255, 255, 255, 255)
            border_color = (0, 0, 0, 255)
        
        # 箭头坐标（右箭头）
        if is_left:
            # 左箭头 - 镜像翻转
            arrow_points = [
                (20, 2),   # 顶部
                (6, 10),   # 左尖
                (14, 10),  # 内凹1
                (14, 16),  # 左下内
                (18, 16),  # 中心下
                (18, 10),  # 内凹2
                (26, 10),  # 右侧
            ]
            hotspot = (6, 6)  # 热点（点击位置）
        else:
            # 右箭头
            arrow_points = [
                (12, 2),   # 顶部
                (26, 10),  # 右尖
                (18, 10),  # 内凹1
                (18, 16),  # 右下内
                (14, 16),  # 中心下
                (14, 10),  # 内凹2
                (6, 10),   # 左侧
            ]
            hotspot = (6, 6)  # 热点
        
        # 绘制黑色边框（描边）
        for i in range(len(arrow_points)):
            p1 = arrow_points[i]
            p2 = arrow_points[(i + 1) % len(arrow_points)]
            draw.line([p1, p2], fill=border_color, width=2)
        
        # 填充箭头
        draw.polygon(arrow_points, fill=main_color, outline=border_color)
        
        return image, hotspot
    
    def create_hand_cursor(self, is_left=False, color_scheme='default'):
        """创建手型光标（链接选择）"""
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 选择颜色
        if color_scheme == 'blue':
            main_color = (52, 152, 219, 255)
        elif color_scheme == 'green':
            main_color = (46, 204, 113, 255)
        else:
            main_color = (255, 255, 255, 255)
        
        border_color = (0, 0, 0, 255)
        
        # 简化的手型
        if is_left:
            # 左手（镜像）
            palm = [(8, 16), (8, 22), (18, 22), (18, 16)]
            finger1 = [(9, 8), (11, 8), (11, 16), (9, 16)]
            finger2 = [(12, 6), (14, 6), (14, 16), (12, 16)]
            finger3 = [(15, 8), (17, 8), (17, 16), (15, 16)]
            hotspot = (15, 8)
        else:
            # 右手
            palm = [(14, 16), (14, 22), (24, 22), (24, 16)]
            finger1 = [(15, 8), (17, 8), (17, 16), (15, 16)]
            finger2 = [(18, 6), (20, 6), (20, 16), (18, 16)]
            finger3 = [(21, 8), (23, 8), (23, 16), (21, 16)]
            hotspot = (18, 8)
        
        # 绘制手
        for shape in [palm, finger1, finger2, finger3]:
            draw.polygon(shape, fill=main_color, outline=border_color)
        
        return image, hotspot
    
    def create_ibeam_cursor(self, color_scheme='default'):
        """创建文本选择光标（I型）"""
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        if color_scheme == 'blue':
            color = (52, 152, 219, 255)
        elif color_scheme == 'green':
            color = (46, 204, 113, 255)
        else:
            color = (0, 0, 0, 255)
        
        # I型光标
        center_x = 16
        draw.line([(center_x, 4), (center_x, 28)], fill=color, width=2)
        draw.line([(center_x-3, 4), (center_x+3, 4)], fill=color, width=2)
        draw.line([(center_x-3, 28), (center_x+3, 28)], fill=color, width=2)
        
        hotspot = (16, 16)
        return image, hotspot
    
    def create_wait_cursor(self, color_scheme='default'):
        """创建等待光标（沙漏）"""
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        if color_scheme == 'blue':
            color = (52, 152, 219, 255)
        elif color_scheme == 'green':
            color = (46, 204, 113, 255)
        else:
            color = (255, 255, 255, 255)
        
        border = (0, 0, 0, 255)
        
        # 沙漏形状
        hourglass = [
            (10, 6), (22, 6),   # 顶部
            (16, 16),           # 中间
            (22, 26), (10, 26), # 底部
            (16, 16)            # 回到中间
        ]
        
        draw.polygon(hourglass, fill=color, outline=border)
        draw.line([(10, 6), (22, 6)], fill=border, width=2)
        draw.line([(10, 26), (22, 26)], fill=border, width=2)
        
        hotspot = (16, 16)
        return image, hotspot
    
    def create_crosshair_cursor(self, color_scheme='default'):
        """创建十字准星光标"""
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        if color_scheme == 'blue':
            color = (52, 152, 219, 255)
        elif color_scheme == 'green':
            color = (46, 204, 113, 255)
        else:
            color = (0, 0, 0, 255)
        
        center = 16
        # 十字
        draw.line([(center, 4), (center, 28)], fill=color, width=2)
        draw.line([(4, center), (28, center)], fill=color, width=2)
        
        # 中心圆
        draw.ellipse([13, 13, 19, 19], outline=color, width=2)
        
        hotspot = (16, 16)
        return image, hotspot
    
    def save_as_cur(self, image, hotspot, output_path):
        """
        将PIL Image保存为.cur格式
        hotspot: (x, y) 热点坐标
        """
        # 转换为Windows位图格式
        width, height = image.size
        
        # 准备图像数据
        img_bytes = image.tobytes()
        
        # CUR文件头
        # ICONDIR结构
        reserved = 0
        type_cur = 2  # 1=ICO, 2=CUR
        count = 1     # 图像数量
        
        header = struct.pack('<HHH', reserved, type_cur, count)
        
        # ICONDIRENTRY结构
        bWidth = width
        bHeight = height
        bColorCount = 0
        bReserved = 0
        wXHotspot = hotspot[0]
        wYHotspot = hotspot[1]
        
        # 计算图像数据大小
        # BITMAPINFOHEADER + 图像数据
        bitmap_info_size = 40
        image_data_size = width * height * 4  # RGBA
        dwBytesInRes = bitmap_info_size + image_data_size
        dwImageOffset = 6 + 16  # header + direntry
        
        direntry = struct.pack('<BBBBHHLL',
            bWidth, bHeight, bColorCount, bReserved,
            wXHotspot, wYHotspot,
            dwBytesInRes, dwImageOffset
        )
        
        # BITMAPINFOHEADER
        biSize = 40
        biWidth = width
        biHeight = height * 2  # 包含AND mask
        biPlanes = 1
        biBitCount = 32
        biCompression = 0
        biSizeImage = image_data_size
        biXPelsPerMeter = 0
        biYPelsPerMeter = 0
        biClrUsed = 0
        biClrImportant = 0
        
        bitmapinfo = struct.pack('<LLLHHLLLLLL',
            biSize, biWidth, biHeight, biPlanes, biBitCount,
            biCompression, biSizeImage,
            biXPelsPerMeter, biYPelsPerMeter,
            biClrUsed, biClrImportant
        )
        
        # 图像数据（需要翻转，因为BMP格式从底部开始）
        pixels = []
        for y in range(height - 1, -1, -1):
            for x in range(width):
                r, g, b, a = image.getpixel((x, y))
                # Windows使用BGRA格式
                pixels.append(struct.pack('BBBB', b, g, r, a))
        
        pixel_data = b''.join(pixels)
        
        # AND mask（全部为0，因为我们使用alpha通道）
        and_mask = b'\x00' * (width * height // 8)
        
        # 写入文件
        with open(output_path, 'wb') as f:
            f.write(header)
            f.write(direntry)
            f.write(bitmapinfo)
            f.write(pixel_data)
            f.write(and_mask)
        
        return output_path
    
    def generate_all_cursors(self):
        """生成所有光标文件"""
        print("开始生成光标文件...")
        
        # 生成左右手基础光标（系统方案用）
        print("\n1. 生成基础箭头光标...")
        
        # 左箭头（默认白色）
        img, hotspot = self.create_arrow_cursor(is_left=True, color_scheme='default')
        self.save_as_cur(img, hotspot, self.output_dir / "left_arrow.cur")
        print("  ✓ left_arrow.cur")
        
        # 右箭头（默认白色）
        img, hotspot = self.create_arrow_cursor(is_left=False, color_scheme='default')
        self.save_as_cur(img, hotspot, self.output_dir / "right_arrow.cur")
        print("  ✓ right_arrow.cur")
        
        # 生成自定义光标包
        print("\n2. 生成自定义光标包...")
        
        # 左手光标包（蓝色主题）
        print("\n  左手光标包（蓝色）:")
        img, hotspot = self.create_arrow_cursor(is_left=True, color_scheme='blue')
        self.save_as_cur(img, hotspot, self.output_dir / "left_arrow.cur")
        print("    ✓ left_arrow.cur")
        
        img, hotspot = self.create_hand_cursor(is_left=True, color_scheme='blue')
        self.save_as_cur(img, hotspot, self.output_dir / "left_hand.cur")
        print("    ✓ left_hand.cur")
        
        img, hotspot = self.create_ibeam_cursor(color_scheme='blue')
        self.save_as_cur(img, hotspot, self.output_dir / "left_ibeam.cur")
        print("    ✓ left_ibeam.cur")
        
        img, hotspot = self.create_wait_cursor(color_scheme='blue')
        self.save_as_cur(img, hotspot, self.output_dir / "left_wait.cur")
        print("    ✓ left_wait.cur")
        
        img, hotspot = self.create_crosshair_cursor(color_scheme='blue')
        self.save_as_cur(img, hotspot, self.output_dir / "left_crosshair.cur")
        print("    ✓ left_crosshair.cur")
        
        # 右手光标包（绿色主题）
        print("\n  右手光标包（绿色）:")
        img, hotspot = self.create_arrow_cursor(is_left=False, color_scheme='green')
        self.save_as_cur(img, hotspot, self.output_dir / "right_arrow.cur")
        print("    ✓ right_arrow.cur")
        
        img, hotspot = self.create_hand_cursor(is_left=False, color_scheme='green')
        self.save_as_cur(img, hotspot, self.output_dir / "right_hand.cur")
        print("    ✓ right_hand.cur")
        
        img, hotspot = self.create_ibeam_cursor(color_scheme='green')
        self.save_as_cur(img, hotspot, self.output_dir / "right_ibeam.cur")
        print("    ✓ right_ibeam.cur")
        
        img, hotspot = self.create_wait_cursor(color_scheme='green')
        self.save_as_cur(img, hotspot, self.output_dir / "right_wait.cur")
        print("    ✓ right_wait.cur")
        
        img, hotspot = self.create_crosshair_cursor(color_scheme='green')
        self.save_as_cur(img, hotspot, self.output_dir / "right_crosshair.cur")
        print("    ✓ right_crosshair.cur")
        
        # 生成预览图
        print("\n3. 生成预览图...")
        self.generate_preview_images()
        
        print("\n✓ 所有光标生成完成！")
        print(f"  输出目录: {self.output_dir.absolute()}")
        return True
    
    def generate_preview_images(self):
        """生成光标预览图"""
        preview_size = 128
        
        # 左手预览
        left_preview = Image.new('RGBA', (preview_size * 5, preview_size), (240, 240, 240, 255))
        
        cursors = ['arrow', 'hand', 'ibeam', 'wait', 'crosshair']
        for i, cursor_name in enumerate(cursors):
            img, _ = getattr(self, f'create_{cursor_name}_cursor')(is_left=True, color_scheme='blue')
            # 放大到preview_size
            img_large = img.resize((preview_size, preview_size), Image.Resampling.LANCZOS)
            left_preview.paste(img_large, (i * preview_size, 0), img_large)
        
        left_preview.save(self.output_dir / "preview_left.png")
        print("  ✓ preview_left.png")
        
        # 右手预览
        right_preview = Image.new('RGBA', (preview_size * 5, preview_size), (240, 240, 240, 255))
        
        for i, cursor_name in enumerate(cursors):
            if cursor_name in ['arrow', 'hand']:
                img, _ = getattr(self, f'create_{cursor_name}_cursor')(is_left=False, color_scheme='green')
            else:
                img, _ = getattr(self, f'create_{cursor_name}_cursor')(color_scheme='green')
            img_large = img.resize((preview_size, preview_size), Image.Resampling.LANCZOS)
            right_preview.paste(img_large, (i * preview_size, 0), img_large)
        
        right_preview.save(self.output_dir / "preview_right.png")
        print("  ✓ preview_right.png")

if __name__ == "__main__":
    generator = CursorGenerator()
    generator.generate_all_cursors()
    input("\n按回车键退出...")

