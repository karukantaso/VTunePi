import cv2, socket, struct, time
from pythonosc.udp_client import SimpleUDPClient

PC_IP = "192.168.0.109"   # あなたのPCのIPv4アドレス
PC_PORT = 39541

vmc_client = SimpleUDPClient(PC_IP, PC_PORT)

# 高速カメラ設定
'''
cap = cv2.VideoCapture(
    "v4l2src device=/dev/video0 ! video/x-raw, width=640, height=480, framerate=30/1 ! videoconvert ! appsink", 
    cv2.CAP_GSTREAMER
)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)    # **320x240高速**
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
cap.set(cv2.CAP_PROP_FPS, 30)
'''
import numpy as np

# フレームカウンタ初期化
frame_count = 0
fps = 0.0

# テスト用固定画像（カメラ不要）
ret, frame = True, np.zeros((480, 640, 3), dtype=np.uint8)
frame_count += 1

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# 安全な終了ログ（変数未定義対応）
frame_count = getattr(locals(), 'frame_count', 0)
avg_fps = getattr(locals(), 'fps', 0.0) if 'fps' in locals() else 0.0
print(f"✅ ULTIMATE VTuber終了  総フレーム:{frame_count}  平均FPS:{avg_fps:.1f}")
print("📱 顔テスト → OSC送信 → VSeeFace同期確認")

start_time = time.time()
frame_count = 0

try:
    while time.time() - start_time < 60:  # **60秒自動終了**
        ret, frame = True, np.zeros((480, 640, 3), dtype=np.uint8)
        #ret, frame = cap.read()
        if not ret: continue
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # **高速パラメータ**
        faces = face_cascade.detectMultiScale(gray, 1.2, 3, 0, (50,50))
        
        frame_count += 1
        fps = frame_count / (time.time() - start_time)
        
        if len(faces) > 0:
            (x, y, w, h) = faces[0]
            eye_y = float(y) / 240.0
            mouth_y = float(y + h) / 240.0
            head_x = float(x + w/2) / 320.0

            # 0.0〜1.0の範囲にクリップ（念のため）
            mouth_open = max(0.0, min(1.0, mouth_y))

            # VMC: MouthOpen だけ送信
            # /VMC/Ext/Blend/Val (string name, float value)
            vmc_client.send_message("/VMC/Ext/Blend/Val", ["JawOpen", float(mouth_open)])
            # 反映トリガ
            vmc_client.send_message("/VMC/Ext/Blend/Apply", [])

            print(f"⚡FPS:{fps:.1f} 👄MouthOpen:{mouth_open:.2f} (f:{frame_count})")
        else:
            print(f"⚡FPS:{fps:.1f} 😶 顔なし (f:{frame_count})")
    
except KeyboardInterrupt:
    print("\n⏹️ Ctrl+C 正常終了")
finally:
    #cap.release()

    # 62行目も19行目と同じ防御コードに統一
    frame_count = getattr(locals(), 'frame_count', 0)
    avg_fps = getattr(locals(), 'fps', 0.0) if 'fps' in locals() else 0.0
    print(f"✅ ULTIMATE VTuber終了  総フレーム:{frame_count}  平均FPS:{avg_fps:.1f}")
