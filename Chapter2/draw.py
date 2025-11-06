import cv2
import numpy as np

# Biến toàn cục
drawing = False 
prev_point = (-1, -1) # Biến để lưu tọa độ điểm trước đó

# Hàm callback cho sự kiện chuột
def draw_smoothly(event, x, y, flags, param):
    global drawing, prev_point

    # Khi nhấn chuột trái xuống
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        # Ghi nhận điểm bắt đầu
        prev_point = (x, y)

    # Khi di chuyển chuột
    elif event == cv2.EVENT_MOUSEMOVE:
        # Nếu đang trong trạng thái vẽ
        if drawing == True:
            # Vẽ một đường thẳng từ điểm trước đó đến điểm hiện tại
            cv2.line(image_canvas, prev_point, (x, y), (0, 0, 255), 5)
            # CẬP NHẬT điểm trước đó thành điểm hiện tại cho lần vẽ tiếp theo
            prev_point = (x, y)

    # Khi nhả chuột trái ra
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        # Vẽ nốt đoạn cuối cùng để kết thúc nét vẽ
        cv2.line(image_canvas, prev_point, (x, y), (0, 0, 255), 5)


# --- CHƯƠNG TRÌNH CHÍNH ---

image_path = 'anh_goc.png'
original_image = cv2.imread(image_path)

if original_image is None:
    print(f"Lỗi: Không thể tìm thấy hoặc mở ảnh tại đường dẫn: {image_path}")
else:
    image_canvas = original_image.copy()
    window_name = 'Ve sieu muot - Nhan Q de Thoat, C de Xoa'

    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, draw_smoothly)

    print("Da san sang! Hay nhan va keo chuot trai de ve.")
    print("Nhan 'q' de thoat, 'c' de xoa.")

    while True:
        cv2.imshow(window_name, image_canvas)
        
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('c'):
            image_canvas = original_image.copy()
            print("Da xoa het hinh ve!")

    cv2.destroyAllWindows()