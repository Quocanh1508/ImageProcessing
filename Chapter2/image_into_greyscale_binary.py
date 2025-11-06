import cv2
import numpy as np
image_path = 'anh_goc.png' 

original_image = cv2.imread(image_path)

if original_image is None:
    print(f"Lỗi: Không thể tìm thấy hoặc mở ảnh tại đường dẫn: {image_path}")
    print("Vui lòng kiểm tra lại đường dẫn và tên file của bạn.")
else:
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    ret, binary_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
    cv2.imshow('Anh Goc', original_image)
    cv2.imshow('Anh Xam (Grayscale)', gray_image)
    cv2.imshow('Anh Nhi Phan (Binary)', binary_image)

    print("Đã hiển thị 3 cửa sổ ảnh. Nhấn phím bất kỳ trên một trong các cửa sổ để thoát.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()