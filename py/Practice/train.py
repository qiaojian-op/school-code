import numpy as np
import tensorflow as tf
from tensorflow import keras
import matplotlib.pyplot as plt

fashion_misit=keras.datasets.fashion_mnist

(train_images,train_labels),(test_images,test_labels)=fashion_misit.load_data()

class_names=['t-shirts', 'Trouser', 'Pullover', 'Dress', 'Coat' ,'Sandal', 'Shirt', 'Sneaker', 'Bag' , 'Boot']

print("原始训练集形状：", train_images.shape)
print("前 10 个标签：", train_labels[:10])

# 只取少量样本做快速测试
train_images = train_images[:1000].astype("float32") / 255.0
train_labels = train_labels[:1000]
test_images = test_images[:200].astype("float32") / 255.0
test_labels = test_labels[:200]

model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28, 28)),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(10, activation="softmax"),
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)

model.fit(train_images, train_labels, epochs=3, validation_data=(test_images, test_labels))
test_loss, test_accuracy = model.evaluate(test_images, test_labels, verbose=0)
print(f"测试集准确率：{test_accuracy:.2%}")

