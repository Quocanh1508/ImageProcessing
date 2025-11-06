import cv2
import numpy as np

image_path = 'anh_goc.png'
original_image = cv2.imread(image_path)

if original_image is None:
    print(f"Lỗi: Không thể tìm thấy hoặc mở ảnh tại đường dẫn: {image_path}")
    print("Vui lòng kiểm tra lại đường dẫn và tên file của bạn.")
else:
    average_blur = cv2.blur(original_image, (7, 7))
    median_blur = cv2.medianBlur(original_image, 5)
    gaussian_blur = cv2.GaussianBlur(original_image, (7, 7), 0)

    cv2.imshow('Anh Goc', original_image)
    cv2.imshow('Lam Mo Trung Binh (Average)', average_blur)
    cv2.imshow('Lam Mo Trung Vi (Median)', median_blur)
    cv2.imshow('Lam Mo Gaussian', gaussian_blur)
    print("Đã hiển thị 4 cửa sổ ảnh. Nhấn phím bất kỳ trên một trong các cửa sổ để thoát.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()