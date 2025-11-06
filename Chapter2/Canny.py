import cv2

image_path = 'anh_goc.png'

original_image = cv2.imread(image_path)

if original_image is None:
    print(f"Lỗi: Không thể tìm thấy hoặc mở ảnh tại đường dẫn: {image_path}")
    print("Vui lòng kiểm tra lại đường dẫn và tên file của bạn.")
else:
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    
    edges_image = cv2.Canny(gray_image, 100, 200)

    cv2.imshow('Anh Goc', original_image)
    cv2.imshow('Anh Phat Hien Canh (Canny)', edges_image)

    cv2.waitKey(0)

    cv2.destroyAllWindows()