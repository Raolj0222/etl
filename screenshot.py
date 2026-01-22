import tkinter as tk
from PIL import Image, ImageTk, Image as PILImage
import pyautogui
import keyboard
import threading
import pystray
from screeninfo import get_monitors

class ScreenshotTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Screenshot Tool")
        self.root.geometry("400x100")

        # 添加关闭按钮
        close_button = tk.Button(root, text="关闭", command=self.quit)
        close_button.pack(pady=20)

        # 启动监听热键的线程
        self.hotkey_thread = threading.Thread(target=self.listen_for_hotkey, daemon=True)
        self.hotkey_thread.start()

        # 启动托盘图标
        self.create_tray_icon()

    def create_tray_icon(self):
        # 确保使用正确的图标路径
        icon_path = "path/to/icon.png"  # 替换为你的图标路径
        try:
            image = PILImage.open(icon_path)
        except Exception as e:
            print(f"无法加载图标: {e}")
            image = PILImage.new("RGB", (64, 64), "white")  # 创建一个简单的白色图标作为备用

        menu = (pystray.MenuItem('显示', self.show_window), pystray.MenuItem('退出', self.quit),)
        self.tray_icon = pystray.Icon("name", image, "截图工具", menu)
        self.tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
        self.tray_thread.start()

    def show_window(self):
        self.root.after(0, self.root.deiconify)

    def hide_window(self):
        self.root.withdraw()

    def quit(self):
        self.tray_icon.stop()
        self.root.quit()

    def listen_for_hotkey(self):
        # 监听热键组合，示例为 'ctrl+shift+s'
        while True:
            keyboard.wait('ctrl+shift+s')
            self.take_screenshots()

    def take_screenshots(self):
        # 获取所有屏幕的信息
        monitors = get_monitors()
        screenshots = [pyautogui.screenshot(region=(m.x, m.y, m.width, m.height)) for m in monitors]

        # 将所有屏幕的截图拼接在一起
        total_width = sum(m.width for m in monitors)
        max_height = max(m.height for m in monitors)
        self.combined_screenshot = Image.new('RGB', (total_width, max_height))

        offset_x = 0
        for idx, img in enumerate(screenshots):
            self.combined_screenshot.paste(img, (offset_x, 0))
            offset_x += monitors[idx].width

        self.show_screenshot_window()

    def show_screenshot_window(self):
        screenshot_window = tk.Toplevel(self.root)
        screenshot_window.attributes("-fullscreen", True)
        screenshot_window.attributes("-topmost", True)
        screenshot_window.lift()

        canvas = tk.Canvas(screenshot_window, cursor="cross")
        canvas.pack(fill=tk.BOTH, expand=tk.YES)
        self.image = ImageTk.PhotoImage(self.combined_screenshot)
        canvas.create_image(0, 0, anchor=tk.NW, image=self.image)
        canvas.bind("<ButtonPress-1>", self.on_button_press)
        canvas.bind("<B1-Motion>", self.on_mouse_drag)
        canvas.bind("<ButtonRelease-1>", self.on_button_release)

        self.screenshot_window = screenshot_window
        self.canvas = canvas
        self.rect = None

    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = self.screenshot_window.winfo_y()

        if self.rect:
            self.canvas.delete(self.rect)
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline='red')

    def on_mouse_drag(self, event):
        cur_x, cur_y = (event.x, event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, cur_x, cur_y)

    def on_button_release(self, event):
        end_x, end_y = (event.x, event.y)
        self.capture_screenshot(self.start_x, self.start_y, end_x, end_y)
        self.screenshot_window.destroy()  # 关闭截图窗口

    def capture_screenshot(self, start_x, start_y, end_x, end_y):
        if start_x > end_x:
            start_x, end_x = end_x, start_x
        if start_y > end_y:
            start_y, end_y = end_y, start_y

        region = (start_x, start_y, end_x, end_y)
        screenshot = self.combined_screenshot.crop(region)
        screenshot.save("screenshot.png")
        self.display_screenshot(screenshot)

    def display_screenshot(self, screenshot):
        new_window = tk.Toplevel(self.root)
        new_window.title("Captured Screenshot")

        img = ImageTk.PhotoImage(screenshot)
        panel = tk.Label(new_window, image=img)
        panel.image = img  # 保持引用，避免被垃圾回收
        panel.pack(side="bottom", fill="both", expand="yes")

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenshotTool(root)
    app.hide_window()  # 启动时隐藏主窗口
    root.mainloop()
