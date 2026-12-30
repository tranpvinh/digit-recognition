# Digit Recognition

Dự án nhận diện chữ số viết tay (0–9) sử dụng bộ dữ liệu **MNIST** và mạng Neural Network với TensorFlow / Keras.

## Cấu trúc thư mục

- `train.ipynb`: Notebook tiền xử lý dữ liệu, xây dựng, huấn luyện và đánh giá mô hình.
- `digit_recognition.keras`: File mô hình đã huấn luyện sẵn.
- `requirements.txt`: Các thư viện Python cần thiết.

## Kiến trúc & Kết quả mô hình

- **Input:** Ảnh xám `28x28` (được chuẩn hóa bằng `tf.keras.utils.normalize`)
- **Mô hình (`Sequential`):**
  - `Flatten(28, 28)` → `784`
  - `Dense(128, activation='relu')`
  - `Dense(128, activation='relu')`
  - `Dense(10, activation='softmax')`
- **Huấn luyện:** 4 epochs, optimizer `adam`, loss `sparse_categorical_crossentropy`
- **Độ chính xác trên tập test:** **97.28%**

## Cài đặt & Sử dụng

1. Cài đặt thư viện:
   ```bash
   pip install -r requirements.txt
   ```

2. Chạy lại quá trình huấn luyện bằng cách mở `train.ipynb`, hoặc tải trực tiếp model đã train sẵn trong Python:
   ```python
   import tensorflow as tf

   model = tf.keras.models.load_model("digit_recognition.keras")
   ```
