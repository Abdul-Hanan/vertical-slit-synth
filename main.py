import cv2
import numpy as np

def generate_synthetic_image(width=400, height=300):
    """Generates a colorful synthetic test image with gradients and shapes."""
    image = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Create a smooth horizontal gradient background
    for x in range(width):
        r = int(255 * (x / width))
        g = int(255 * (1 - (x / width)))
        b = int(128 + 127 * np.sin(x / 20.0))
        image[:, x] = (b, g, r)
        
    # Draw some intersecting geometric elements to make the center column interesting
    cv2.circle(image, (width // 2, height // 2), 80, (0, 255, 255), -1)
    cv2.rectangle(image, (width // 2 - 40, 50), (width // 2 + 40, height - 50), (255, 0, 255), -1)
    cv2.line(image, (0, 0), (width, height), (255, 255, 255), 6)
    
    return image

def main():
    print("Generating synthetic test image...")
    input_image = generate_synthetic_image(width=600, height=400)
    
    # Save the input image for reference
    cv2.imwrite("input_image.png", input_image)
    print("Saved input_image.png")

    height, width, _ = input_image.shape
    
    # Find the vertical center column index
    center_x = width // 2
    
    # Extract the vertical center column (shape: (height, 1, 3))
    center_column = input_image[:, center_x:center_x+1]
    
    # Stretch the 1-pixel-wide slice horizontally to match the original image width
    output_width = width
    stretched_slice = cv2.resize(center_column, (output_width, height), interpolation=cv2.INTER_NEAREST)
    
    # Save the resulting visualization
    output_filename = "column_slice_output.png"
    cv2.imwrite(output_filename, stretched_slice)
    print(f"Extracted center column (x={center_x}), stretched, and saved to {output_filename}")

if __name__ == "__main__":
    main()