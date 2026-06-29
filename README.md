# Task-02: Image Generation with Pre-trained Models

## Objective

The objective of this project is to generate images from text prompts using a pre-trained Stable Diffusion model provided by KerasCV.

## Technologies Used

- Python
- TensorFlow
- KerasCV
- Matplotlib

## Project Structure

```
Task-02-StableDiffusion/
│
├── app.py
├── requirements.txt
├── README.md
└── output/
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

Execute the following command:

```bash
python app.py
```

Enter any text prompt when prompted.

Example:

```
A futuristic city at sunset
```

The generated image will be displayed on the screen and automatically saved in the `output` folder as:

```
generated_image.png
```

## Sample Prompts

- A futuristic robot in Tokyo
- A beautiful mountain landscape at sunrise
- A cyberpunk city at night
- An astronaut riding a horse
- A cute panda studying computer science

## Output

The generated image is saved in:

```
output/generated_image.png
```