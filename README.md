# Digit Recognition

Ứng dụng web nhận diện chữ số viết tay (0–9) huấn luyện trên bộ dữ liệu **MNIST** với TensorFlow / Keras và chạy trực tiếp trên trình duyệt bằng **TensorFlow.js**.

**Demo:** https://tranpvinh.github.io/digit-recognition/

## Cấu trúc thư mục

- `index.html`: Giao diện vẽ chữ số và dự đoán trực tiếp trên trình duyệt.
- `tfjs_model/`: Mô hình đã chuyển sang định dạng TensorFlow.js (`model.json`, `group1-shard1of1.bin`).
- `train.ipynb`: Notebook huấn luyện mô hình với MNIST.
- `digit_recognition.keras`: Mô hình Keras đã huấn luyện sẵn.
- `requirements.txt`: Danh sách thư viện Python để train lại mô hình.

## Mô hình

- **Input:** Ảnh xám `28x28` (chuẩn hóa L2 theo `axis=1`).
- **Kiến trúc (`Sequential`):** `Flatten(28, 28)` → `Dense(128, relu)` → `Dense(128, relu)` → `Dense(10, softmax)`.
- **Huấn luyện:** 4 epochs, optimizer `adam`, loss `sparse_categorical_crossentropy`.
- **Độ chính xác (test):** **97.28%**.

## Cách chạy

### 1. Chạy ứng dụng web
Mở terminal tại thư mục dự án và khởi chạy local server:

```bash
python -m http.server 8000
```

Sau đó truy cập `http://localhost:8000` trên trình duyệt, vẽ chữ số lên khung và bấm **Guess this digit**.

> **Lưu ý:** Cần chạy qua local server (như `http.server` hoặc Live Server), không mở trực tiếp file `index.html` bằng `file://` vì trình duyệt sẽ chặn load `tfjs_model/model.json`.

### 2. Train lại mô hình (tùy chọn)
```bash
pip install -r requirements.txt
```
Mở `train.ipynb` và chạy lại toàn bộ các cell để tạo file `digit_recognition.keras` mới.

### 3. Chuyển đổi sang TensorFlow.js (tùy chọn)
Trên môi trường Linux / Google Colab, cài `tensorflowjs` và convert từ `SavedModel`:

```python
import tensorflow as tf

model = tf.keras.models.load_model("digit_recognition.keras")
model.export("saved_model")
```

```bash
tensorflowjs_converter --input_format=tf_saved_model saved_model tfjs_model
```
