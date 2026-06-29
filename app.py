import os
import keras_cv
import matplotlib.pyplot as plt

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

print("Loading Stable Diffusion model...")
print("This may take a few minutes the first time...")

# Load Stable Diffusion
model = keras_cv.models.StableDiffusion(
    img_width=512,
    img_height=512
)

# Get prompt
prompt = input("Enter your image prompt: ")

print("\nGenerating image... Please wait...\n")

# Generate image
images = model.text_to_image(
    prompt,
    batch_size=1
)

# Save automatically
save_path = "output/generated_image.png"
plt.imsave(save_path, images[0])

print(f"Image saved automatically at: {save_path}")

# Display image
plt.imshow(images[0])
plt.axis("off")
plt.show()py -3.12 app.py