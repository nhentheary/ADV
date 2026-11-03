---
editor_options:
  markdown:
    wrap: 72
---

# Class Activity Summary – ADV

## 1. Hugging Face

Hugging Face is a platform where we can find pre-trained AI models and
datasets. Fine-tuning means training an existing model with new data so
it can perform a specific task better.

## 2. Unsloth

Unsloth is a tool that helps fine-tune Large Language Models (LLMs)
faster and use less memory.

## 3. Model Selection

Model selection means choosing the right model for a specific task.

**Important factors include:**

-   Task alignment
-   Model architecture
-   Model size and complexity
-   Performance benchmarking
-   Community support and documentation

## 4. Model Loader

A model loader is used to load a pre-trained model and its weights into
memory so it can be used for training or making predictions.

There are two common ways to load a model:

-   **AutoModel:** Automatically selects the appropriate model class
    based on the model configuration.
-   **Specific Model Class:** Loads a model using its exact architecture
    class.

## 5. Processor Loader

A processor prepares input data before sending it to the model. It can
handle text, images, audio, and multimodal data.

`AutoProcessor` automatically selects the suitable processor based on
the model. It can handle tokenization, image processing, and audio
processing.

## 6. LoRA (Low-Rank Adaptation)

LoRA is a fine-tuning technique that keeps the original model weights
frozen and trains two smaller matrices, A and B, instead. This helps
reduce memory usage and the number of trainable parameters.

**Example:**

-   Full fine-tuning: 262,144 parameters.
-   LoRA: 8,192 trainable parameters.

LoRA reduces the number of trainable parameters by approximately 97%.

## Conclusion

Fine-tuning helps adapt pre-trained models to specific tasks. Model
selection, model loading, and processor loading are important steps in
this process. LoRA makes fine-tuning more efficient by reducing the
number of parameters that need to be trained.
