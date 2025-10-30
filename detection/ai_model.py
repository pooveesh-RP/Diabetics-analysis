import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model # type: ignore
from tensorflow.keras.preprocessing import image # type: ignore
from PIL import Image,ImageOps
import io
import os
from django.conf import settings

#model = load_model('cnn_model_best.hdf5')

class RetinopathyDetector:
    def __init__(self):
        self.input_size = (224, 224)
        self.model = None
        self.class_names = ['No DR', 'Mild', 'Moderate', 'Severe', 'Proliferative DR']
        self.load_model()
    
    # REPLACE IT WITH THIS
    def load_model(self):
        """Load the pre-trained model"""
        try:
            # Build the path to our newly trained model
            #model_path = os.path.join(settings.BASE_DIR, 'cnn_model_best.hdf5')
            model_path = os.path.join(settings.BASE_DIR, 'cnn_model_best.keras')

            if os.path.exists(model_path):
                print(f"--- Successfully loading REAL model from: {model_path} ---")
                self.model = load_model(model_path)
            else:
                print(f"--- WARNING: cnn_model_best.hdf5 not found. Loading PLACEHOLDER. ---")
                self.model = self.create_placeholder_model()
        except Exception as e:
            print(f"--- ERROR loading real model: {e}. Loading PLACEHOLDER. ---")
            self.model = self.create_placeholder_model()
    
    def create_placeholder_model(self):
        """Create a simple placeholder model for demonstration"""
        model = tf.keras.Sequential([
            tf.keras.layers.Flatten(input_shape=(224, 224, 3)),
            tf.keras.layers.Dense(128, activation='relu'),
            tf.keras.layers.Dense(5, activation='softmax')
        ])
        return model
    
    def preprocess_image(self, img,enhance=True):
        if isinstance(img, bytes):
            img = Image.open(io.BytesIO(img))

        # Force RGB
        img = img.convert('RGB')

        img = img.resize(self.input_size)
        if enhance:
            img = ImageOps.autocontrast(img)
            img = ImageOps.equalize(img)

        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0

        return img_array


    
    def predict(self, image_data):
        """Make prediction on the image"""
        try:
            # Preprocess the image
            processed_image = self.preprocess_image(image_data)
            
            # Make prediction
            predictions = self.model.predict(processed_image)
            predicted_class = np.argmax(predictions[0])
            confidence = np.max(predictions[0])
            
            return self.class_names[predicted_class], float(confidence)
        except Exception as e:
            print(f"Error during prediction: {e}")
            return "Error", 0.0

# Global instance of the detector
detector = RetinopathyDetector()