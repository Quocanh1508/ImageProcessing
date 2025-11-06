import cv2

image_path = 'anh_goc.png'

original_image = cv2.imread(image_path)

if original_image is None:
    print(f"Lỗi: Không thể tìm thấy hoặc mở ảnh tại đường dẫn: {image_path}")
    print("Vui lòng kiểm tra lại đường dẫn và tên file của bạn.")
else:

    cropped_image = original_image[150:300, 200:400]
    new_dimensions = (400, 300)
    resized_image = cv2.resize(original_image, new_dimensions)
    
    cv2.imshow('Anh Goc', original_image)
    cv2.imshow('Anh Da Cat (Cropped)', cropped_image)
    cv2.imshow('Anh Thay Doi Kich Thuoc (Resized)', resized_image)
    
    cv2.waitKey(0)

    cv2.destroyAllWindows()