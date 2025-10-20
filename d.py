import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY
def generate_image_from_text(prompt):
    """generates an image from a text prompt using the stable diffusion api"""
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {"Authorization": f"BEarer {HF_API_KEY}"}
    payload = {"inputs": prompt} 
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
def post_process_image(image):
    enhancer = ImageEnhance.Brightness(image)
    contrast_image = enhancer.enhance(1.3)
    soft_focus_image = contrast_image.filter(ImageFilter.GaussianBlur(radius=2))
    return soft_focus_image
def main():
    print("Welcome to the post processing majic workshop!")
    print("THis program generates an image from text and applies post_processing effects.")
    print("Type 'exit' to quit. \n")
    while True:
        user_input = input("Enter a description fro the image \n")
        if user_input.lower() == 'exit':
            print("goodbye!")
            break
        try:
            print("\n generating image...")
            image= generate_image_from_text(user_input)
            print("Applying post-processing effects...\n")
            processed_image = post_process_image(image)
            processed_image.show()
            save_option = input("Do you want to save the processed image? (yes/no):").strip().lower()
            if save_option == "yes":
                file_name = input("Enter a name for the image file (witout extension):").strip()
                processed_image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")
            print("-" * 80 + "\n")
        except Exception as e:
              print(f"An error occured: {e}\n")
if __name__ == "__main__":
    main()