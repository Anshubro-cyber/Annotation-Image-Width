import cv2
import matplotlib.pyplot as plt

# Step 1: Load the Image
image_path = 'example.jpg'  
image = cv2.imread(image_path)

# Check if image loaded correctly
if image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

# Convert BGR to RGB for matplotlib display
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Get image dimensions
height, width, _ = image_rgb.shape

# Step 2: Draw Two Vertical Rectangles to Visualize Width Measurement
# Rectangle 1: Left region
rect1_x, rect1_y = 50, 100
rect1_width, rect1_height = 100, 150
cv2.rectangle(image_rgb, (rect1_x, rect1_y),
              (rect1_x + rect1_width, rect1_y + rect1_height),
              (255, 255, 0), 3)  # Yellow rectangle

# Rectangle 2: Right region
rect2_x = width - rect1_width - 50
rect2_y = 100
rect2_width, rect2_height = rect1_width, rect1_height
cv2.rectangle(image_rgb, (rect2_x, rect2_y),
              (rect2_x + rect2_width, rect2_y + rect2_height),
              (255, 0, 255), 3)  # Magenta rectangle

# Step 3: Draw Centers of Rectangles
center1 = (rect1_x + rect1_width // 2, rect1_y + rect1_height // 2)
center2 = (rect2_x + rect2_width // 2, rect2_y + rect2_height // 2)
cv2.circle(image_rgb, center1, 10, (0, 255, 0), -1)  # Green circle
cv2.circle(image_rgb, center2, 10, (0, 0, 255), -1)  # Red circle

# Step 4: Draw Line Between Centers (Representing Width)
cv2.line(image_rgb, center1, center2, (0, 255, 255), 3)  # Yellow line

# Step 5: Draw Bi-Directional Arrow Showing Image Width
arrow_start = (50, height - 50)
arrow_end = (width - 50, height - 50)

# Draw the arrow (left to right and right to left)
cv2.arrowedLine(image_rgb, arrow_start, arrow_end, (255, 255, 255), 3, tipLength=0.05)
cv2.arrowedLine(image_rgb, arrow_end, arrow_start, (255, 255, 255), 3, tipLength=0.05)

# Annotate the width value
font = cv2.FONT_HERSHEY_SIMPLEX
text_position = (width // 2 - 100, height - 60)
cv2.putText(image_rgb, f'Width: {width}px', text_position, font, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

# Step 6: Add Labels for Regions
cv2.putText(image_rgb, 'Left Region', (rect1_x, rect1_y - 10), font, 0.6, (255, 255, 0), 2, cv2.LINE_AA)
cv2.putText(image_rgb, 'Right Region', (rect2_x, rect2_y - 10), font, 0.6, (255, 0, 255), 2, cv2.LINE_AA)

# Step 7: Display the Annotated Image
plt.figure(figsize=(10, 6))
plt.imshow(image_rgb)
plt.title('Annotated Image with Regions and Bi-Directional Width Arrow')
plt.axis('off')
plt.show()

print(f"✅ Image Width Annotated Successfully: {width} pixels")
