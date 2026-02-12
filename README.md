# ai-text-to-image-pipeline
A simple end-to-end text-to-image generation system using HuggingFace Inference API
# HF Text-to-Image Generator 🎨

## Repository Description
A simple end-to-end text-to-image generation system using HuggingFace Inference API.  
The system takes a text prompt and generates an image using a pretrained model, with basic prompt handling and agent-based execution.

---

## Table of Contents
- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Setup Instructions](#setup-instructions)
- [Example Outputs](#example-outputs)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [Author](#author)
- [License](#license)

---

## Overview
This project demonstrates a functional AI pipeline:

- User provides a text prompt  
- HuggingFace API (Qwen model) processes the prompt  
- Image is generated as output  
- Basic agent starter code is used for workflow execution  

Even though only the HF API is used, the project emphasizes **API integration, prompt experimentation, and end-to-end pipeline building**.

---

## Architecture
User Prompt ↓ HuggingFace API Call ↓ Qwen Model / Image Generation ↓ Generated Image Output

---

## Tech Stack
- Python
- HuggingFace Inference API
- Qwen 2.5-72B-Instruct
- SmolAgents (starter agent code)
- Virtual Environment (`venv`)
- Python packages: `requests`, `Pillow`, `python-dotenv`

---

## Features
- Text-to-image generation  
- HuggingFace API integration  
- Prompt handling and experimentation  
- Basic agent workflow execution  
- End-to-end working pipeline  

---

## Setup Instructions

### 1️⃣ Clone Repository
git clone
https://github.com/srinjan93306-ai/ai-text-to-image-pipeline.git
cd ai-text-to-image-pipeline

### 2️⃣ Create Virtual Environment

### 3️⃣ Install Dependencies

### 4️⃣ Add HuggingFace API Token
Create a `.env` file:

HF_TOKEN=your_huggingface_api_token

---

## Example Outputs

![Example 1](examples/image1.png)  
![Example 2](examples/image2.png)  

*(Place your generated images in the `examples/` folder.)*

---

## Learning Outcomes
Through this project, I gained experience in:

- Using HuggingFace API for real-world models  
- Handling API authentication and tokens  
- Debugging and integrating code with starter agent framework  
- Structuring prompts for better outputs  
- Building an end-to-end AI pipeline

---

## Future Improvements
- Add a Gradio or Streamlit web UI  
- Add logging for easier debugging  
- Allow prompt customization for style and content  
- Deploy as a web application  
- Add support for multiple image models  

---

## Author
Srinjan Ray Banerjee  
BTech Student | AI Systems & Development Enthusiast  

---

## License
This project is licensed under the [MIT License](LICENSE).
