"""
简易版光标生成器
只生成2个文件：左手.cur 和 右手.cur
设计更美观的图标
"""

from PIL import Image, ImageDraw, ImageFont
import struct
from pathlib import Path

class SimpleCursorGenerator:
    """简易光标生成器"""
    
    def __init__(self, output_dir="cursors"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def create_beautiful_arrow(self, is_left=False, style='modern'):
        """
        创建美观的箭头光标
        style: 'modern'(现代), 'classic'(经典), 'cute'(可爱), 'pro'(专业)
        """
        size = 32
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        if style == 'modern':
            # 现代风格：简洁流畅
            return self._create_modern_arrow(draw, size, is_left)
        elif style == 'classic':
            # 经典风格：Windows风格
            return self._create_classic_arrow(draw, size, is_left)
        elif style == 'cute':
            # 可爱风格：圆润
            return self._create_cute_arrow(draw, size, is_left)
        else:  # pro
            # 专业风格：商务感
            return self._create_pro_arrow(draw, size, is_left)
    
    def _create_modern_arrow(self, draw, size, is_left):
        """现代简约风格"""
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 主体颜色（白色带阴影）
        main_color = (255, 255, 255, 255)
        shadow_color = (0, 0, 0, 180)
        border_color = (0, 0, 0, 255)
        
        if is_left:
            # 左箭头 - 优雅的左向箭头
            # 阴影层
            shadow_points = [
                (21, 3), (7, 11), (13, 11), (13, 18), (17, 18), (17, 11), (23, 11)
            ]
            draw.polygon(shadow_points, fill=shadow_color)
            
            # 主体层
            arrow_points = [
                (20, 2), (6, 10), (12, 10), (12, 16), (16, 16), (16, 10), (22, 10)
            ]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            hotspot = (6, 6)
        else:
            # 右箭头
            # 阴影层
            shadow_points = [
                (11, 3), (25, 11), (19, 11), (19, 18), (15, 18), (15, 11), (9, 11)
            ]
            draw.polygon(shadow_points, fill=shadow_color)
            
            # 主体层
            arrow_points = [
                (10, 2), (24, 10), (18, 10), (18, 16), (14, 16), (14, 10), (8, 10)
            ]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            hotspot = (8, 6)
        
        return image, hotspot
    
    def _create_classic_arrow(self, draw, size, is_left):
        """经典Windows风格"""
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        main_color = (255, 255, 255, 255)
        border_color = (0, 0, 0, 255)
        
        if is_left:
            # 左箭头 - 经典风格
            arrow_points = [
                (18, 2), (4, 12), (10, 12), (10, 20), (14, 20), (14, 12), (20, 12)
            ]
            hotspot = (4, 8)
        else:
            # 右箭头
            arrow_points = [
                (14, 2), (28, 12), (22, 12), (22, 20), (18, 20), (18, 12), (12, 12)
            ]
            hotspot = (10, 8)
        
        # 绘制白色填充和黑色边框
        draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
        
        return image, hotspot
    
    def _create_cute_arrow(self, draw, size, is_left):
        """可爱圆润风格"""
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 渐变色（可爱的粉蓝色）
        if is_left:
            main_color = (135, 206, 250, 255)  # 天蓝色
        else:
            main_color = (144, 238, 144, 255)  # 浅绿色
        
        border_color = (100, 100, 100, 255)
        
        if is_left:
            # 左箭头 - 圆润
            # 使用椭圆和圆角矩形组合
            draw.ellipse([4, 8, 12, 16], fill=main_color, outline=border_color, width=2)
            draw.rounded_rectangle([8, 4, 20, 20], radius=4, fill=main_color, outline=border_color, width=2)
            # 箭头尖
            arrow_points = [(20, 8), (26, 12), (20, 16)]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            hotspot = (6, 12)
        else:
            # 右箭头
            draw.ellipse([20, 8, 28, 16], fill=main_color, outline=border_color, width=2)
            draw.rounded_rectangle([12, 4, 24, 20], radius=4, fill=main_color, outline=border_color, width=2)
            arrow_points = [(12, 8), (6, 12), (12, 16)]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            hotspot = (10, 12)
        
        return image, hotspot
    
    def _create_pro_arrow(self, draw, size, is_left):
        """专业商务风格"""
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 深灰色专业配色
        main_color = (245, 245, 245, 255)
        border_color = (50, 50, 50, 255)
        accent_color = (70, 130, 180, 255)  # 钢蓝色
        
        if is_left:
            # 左箭头 - 专业简洁
            arrow_points = [
                (19, 3), (7, 11), (12, 11), (12, 17), (16, 17), (16, 11), (21, 11)
            ]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            # 添加强调线
            draw.line([(12, 11), (16, 11)], fill=accent_color, width=2)
            hotspot = (7, 7)
        else:
            # 右箭头
            arrow_points = [
                (13, 3), (25, 11), (20, 11), (20, 17), (16, 17), (16, 11), (11, 11)
            ]
            draw.polygon(arrow_points, fill=main_color, outline=border_color, width=2)
            draw.line([(16, 11), (20, 11)], fill=accent_color, width=2)
            hotspot = (9, 7)
        
        return image, hotspot
    
    def save_as_cur(self, image, hotspot, output_path):
        """将PIL Image保存为.cur格式"""
        width, height = image.size
        
        # CUR文件头
        reserved = 0
        type_cur = 2
        count = 1
        header = struct.pack('<HHH', reserved, type_cur, count)
        
        # ICONDIRENTRY
        bWidth = width
        bHeight = height
        bColorCount = 0
        bReserved = 0
        wXHotspot = hotspot[0]
        wYHotspot = hotspot[1]
        
        bitmap_info_size = 40
        image_data_size = width * height * 4
        dwBytesInRes = bitmap_info_size + image_data_size
        dwImageOffset = 6 + 16
        
        direntry = struct.pack('<BBBBHHLL',
            bWidth, bHeight, bColorCount, bReserved,
            wXHotspot, wYHotspot,
            dwBytesInRes, dwImageOffset
        )
        
        # BITMAPINFOHEADER
        bitmapinfo = struct.pack('<LLLHHLLLLLL',
            40, width, height * 2, 1, 32, 0, image_data_size, 0, 0, 0, 0
        )
        
        # 图像数据（翻转）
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
    
    def generate_simple_cursors(self, style='modern'):
        """
        生成简易光标（只需2个文件）
        style: 'modern', 'classic', 'cute', 'pro'
        """
        print(f"\n正在生成简易光标（{style}风格）...")
        print("=" * 50)
        
        # 生成左手光标
        print("\n生成左手光标...")
        left_img, left_hotspot = self.create_beautiful_arrow(is_left=True, style=style)
        left_path = self.output_dir / "左手.cur"
        self.save_as_cur(left_img, left_hotspot, left_path)
        print(f"  ✓ {left_path.name}")
        
        # 生成右手光标
        print("\n生成右手光标...")
        right_img, right_hotspot = self.create_beautiful_arrow(is_left=False, style=style)
        right_path = self.output_dir / "右手.cur"
        self.save_as_cur(right_img, right_hotspot, right_path)
        print(f"  ✓ {right_path.name}")
        
        # 生成预览图
        print("\n生成预览图...")
        self._generate_preview(left_img, right_img, style)
        
        print("\n" + "=" * 50)
        print("✓ 光标生成完成！")
        print(f"\n生成位置: {self.output_dir.absolute()}")
        print("\n使用方法：")
        print("  1. 将生成的文件放在 cursors 文件夹")
        print("  2. 运行程序，程序会自动识别")
        print("  3. 支持重命名为任何名字（只要包含'左'或'右'）")
        
        return True
    
    def _generate_preview(self, left_img, right_img, style):
        """生成预览对比图"""
        preview_width = 400
        preview_height = 200
        
        preview = Image.new('RGB', (preview_width, preview_height), (240, 240, 240))
        draw = ImageDraw.Draw(preview)
        
        # 标题
        try:
            font_title = ImageFont.truetype("msyh.ttc", 20)
            font_text = ImageFont.truetype("msyh.ttc", 14)
        except:
            font_title = ImageFont.load_default()
            font_text = ImageFont.load_default()
        
        # 左侧 - 左手
        left_large = left_img.resize((100, 100), Image.Resampling.LANCZOS)
        preview.paste(left_large, (50, 70), left_large)
        draw.text((60, 30), "左手光标", fill=(52, 152, 219), font=font_title)
        
        # 右侧 - 右手
        right_large = right_img.resize((100, 100), Image.Resampling.LANCZOS)
        preview.paste(right_large, (250, 70), right_large)
        draw.text((260, 30), "右手光标", fill=(46, 204, 113), font=font_title)
        
        # 保存
        preview_path = self.output_dir / f"预览-{style}风格.png"
        preview.save(preview_path)
        print(f"  ✓ {preview_path.name}")
    
    def generate_all_styles(self):
        """生成所有风格的光标"""
        styles = {
            'modern': '现代简约',
            'classic': '经典Windows',
            'cute': '可爱圆润',
            'pro': '专业商务'
        }
        
        print("\n" + "=" * 60)
        print("  生成所有风格的光标")
        print("=" * 60)
        
        for style, name in styles.items():
            print(f"\n正在生成 {name} 风格...")
            self.generate_simple_cursors(style=style)
            
            # 为每种风格创建子文件夹
            style_dir = self.output_dir / style
            style_dir.mkdir(exist_ok=True)
            
            # 移动文件到对应文件夹
            for file in self.output_dir.glob("*.cur"):
                if file.parent == self.output_dir:
                    new_path = style_dir / file.name
                    file.rename(new_path)
            
            # 移动预览图
            for file in self.output_dir.glob(f"预览-{style}*.png"):
                new_path = style_dir / file.name
                file.rename(new_path)
        
        print("\n" + "=" * 60)
        print("✓ 所有风格生成完成！")
        print("\n已生成风格：")
        for style, name in styles.items():
            print(f"  • {name} (cursors/{style}/)")
        print("\n请选择一个风格，将文件复制到 cursors/ 根目录即可使用")

def main():
    """主函数 - 提供选择菜单"""
    print("╔══════════════════════════════════════╗")
    print("║    简易版光标生成器                  ║")
    print("║    只需2个文件，支持任意命名          ║")
    print("╚══════════════════════════════════════╝")
    print()
    
    generator = SimpleCursorGenerator()
    
    print("请选择光标风格：")
    print("  1. 现代简约（推荐）")
    print("  2. 经典Windows")
    print("  3. 可爱圆润")
    print("  4. 专业商务")
    print("  5. 生成所有风格")
    print()
    
    choice = input("请输入数字 (1-5) [默认1]: ").strip()
    
    if choice == '2':
        generator.generate_simple_cursors('classic')
    elif choice == '3':
        generator.generate_simple_cursors('cute')
    elif choice == '4':
        generator.generate_simple_cursors('pro')
    elif choice == '5':
        generator.generate_all_styles()
    else:
        generator.generate_simple_cursors('modern')
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()

