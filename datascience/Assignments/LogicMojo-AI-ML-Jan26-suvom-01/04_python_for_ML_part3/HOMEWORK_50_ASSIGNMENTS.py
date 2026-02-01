import math
import numpy as np

# Problem 1: Image Dimensions Handler 
def image_info(imageDimensions):
    height,width,channels=imageDimensions
    greyScale=lambda channels: True if channels==1 else False
    return {'height': height, 'width': width, 'channels': channels, 'total_pixels': height*width, 'is_grayscale': greyScale(channels)}

print(image_info((224, 224, 3)))

#Problem 2: Coordinate Distance Calculator 
def distance(point1, point2):
    return np.sqrt(np.square(point2[0]-point1[0])+np.square(point2[1]-point1[1]))
# Test your solution
print(distance((0, 0), (3, 4)))
print(distance((1, 2), (4, 6)))

#Problem 3: Training Configuration Validator
def validate_config(config):
    output = [True, []]

    learning_rate, batch_size, epochs, optimizer = config

    if not (0.0001 < learning_rate < 1.0):
        output[0] = False
        output[1].append("learning_rate out of range")

    if not (batch_size > 0 and (batch_size & (batch_size - 1)) == 0):
        output[0] = False
        output[1].append("batch_size not power of 2")

    if epochs <= 0:
        output[0] = False
        output[1].append("epochs must be positive")

    if optimizer not in ['adam', 'sgd', 'rmsprop']:
        output[0] = False
        output[1].append("invalid optimizer")

    return tuple(output)
# Test your solution
print(validate_config((0.001, 32, 100, 'adam')))
print(validate_config((2.0, 30, -5, 'bad_optimizer')))

#Problem 4: Data Split Generator

def split_data(total_samples, train_ratio, val_ratio, test_ratio):
    train_indice=int(total_samples *train_ratio)
    train_indices=(0,train_indice)
    val_indice=int((train_indice+(val_ratio*total_samples)))
    val_indices=(train_indice,val_indice)
    test_indice=int((val_indice+(test_ratio*total_samples)))
    test_indices=(val_indice,test_indice)
    return (train_indices,val_indices,test_indices)

# Test your solution
print(split_data(100, 0.7, 0.2, 0.1))
print(split_data(1000, 0.8, 0.1, 0.1))

