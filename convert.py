import sys
import types
sys.modules["tensorflow_decision_forests"] = types.ModuleType("tensorflow_decision_forests")
import tensorflow as tf
from tensorflowjs.converters import tf_saved_model_conversion_v2
# 1. Export .keras -> SavedModel
model = tf.keras.models.load_model("digit_recognition.keras")
model.export("saved_model")
# 2. Convert SavedModel -> tfjs_model
tf_saved_model_conversion_v2.convert_tf_saved_model("saved_model", "tfjs_model")