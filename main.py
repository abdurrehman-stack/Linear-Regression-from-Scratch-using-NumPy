import numpy as np



# Input as space-separated values
x_input = input("Enter 5 numbers for x (space-separated): ")  # e.g., 1 2 3 4 5
y_input = input("Enter 5 numbers for y (space-separated): ")  # e.g., 2 4 6 8 10

# Split and convert to int arrays
x = np.array([int(i) for i in x_input.split(',')])
y = np.array([int(i) for i in y_input.split(',')])

x_mean = np.mean(x)
y_mean=np.mean(y)

numenator = ((x - x_mean)*(y - y_mean))
denumenator = (x- x_mean)**2

beta =  ((x - x_mean)*(y - y_mean)) / (x- x_mean)**2
#beta =  ((x - x_mean)*(y - y_mean)) / (x- x_mean)**2          and      beta =  numenator/denumenator
#beta =  numenator/denumenator

alpha = y_mean - beta*x_mean

pred = beta * x +alpha

print(f'Prediction: {pred[0]:.2f}')