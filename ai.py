from smolagents import CodeAgent, InferenceClientModel, Tool
from huggingface_hub import InferenceClient


HF_TOKEN = your_hf_token

class TextToImageTool(Tool):
    name = "image_generator"
    description = "Generates an image from a detailed text prompt."
    inputs = {
        "prompt": {
            "type": "string",
            "description": "The description of the image to generate.",
        }
    }
    output_type = "image"

    def __init__(self, token):
        super().__init__()
        self.client = InferenceClient("black-forest-labs/FLUX.1-schnell", token=token)

    def forward(self, prompt: str):
        return self.client.text_to_image(prompt)

model = InferenceClientModel(
    model_id="Qwen/Qwen2.5-72B-Instruct",
    token=HF_TOKEN 
)

image_tool = TextToImageTool(token=HF_TOKEN)

agent = CodeAgent(
    tools=[image_tool], 
    model=model
)

print("Agent is starting...")
image = agent.run("Generate an image of cheetah")

if image:
    image.save("cheetah.png")
    print("Success! Image saved as cheetah.png")