import ctypes
cmd = r'cd /d D:\pythonapp\open && python -m manim render -ql "动画源码\第6期_流动的几何.py" FlowingGeometry'
ctypes.windll.user32.OpenClipboard(0)
ctypes.windll.user32.EmptyClipboard()
data = cmd.encode('utf-16-le') + b'\x00\x00'
ctypes.windll.user32.SetClipboardData(13, ctypes.c_int(len(data)))
ctypes.windll.user32.CloseClipboard()
print('copied')
