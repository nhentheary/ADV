
import os
import re
import sys
import numpy as np
import torch
import soundfile as sf
import io

from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_DIR = os.getenv(
    "MODEL_DIR", "/models/spark_tts_khmer_llm"
)
SPARK_TTS_DIR = os.getenv(
    "SPARK_TTS_DIR", "/models/Spark-TTS-0.5B"
)
SPARK_CODE_DIR = os.getenv(
    "SPARK_CODE_DIR", "/Spark-TTS"
)

sys.path.insert(0, SPARK_CODE_DIR)

from sparktts.models.audio_tokenizer import BiCodecTokenizer

device = torch.device("cpu")

model = None
tokenizer = None
audio_tokenizer = None


def load_models():
    global model, tokenizer, audio_tokenizer

    if model is not None:
        return

    print("Loading fine-tuned Khmer Spark-TTS model...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_DIR,
        torch_dtype=torch.float32,
    )

    model.to(device)
    model.eval()

    print("Loading BiCodec audio tokenizer...")

    audio_tokenizer = BiCodecTokenizer(
        SPARK_TTS_DIR,
        device
    )

    audio_tokenizer.feature_extractor.config.output_hidden_states = True
    audio_tokenizer.model.eval()

    print("Khmer Spark-TTS models loaded!")


@torch.inference_mode()
def generate_speech(text: str):
    load_models()

    prompt = (
        "<|task_tts|>"
        "<|start_content|>"
        + text +
        "<|end_content|>"
        "<|start_global_token|>"
    )

    inputs = tokenizer(
        [prompt],
        return_tensors="pt"
    ).to(device)

    output = model.generate(
        **inputs,
        max_new_tokens=2048,
        do_sample=True,
        temperature=0.8,
        top_k=50,
        top_p=1.0,
        eos_token_id=tokenizer.eos_token_id,
        pad_token_id=tokenizer.pad_token_id,
    )

    generated = output[:, inputs.input_ids.shape[1]:]

    decoded = tokenizer.batch_decode(
        generated,
        skip_special_tokens=False
    )[0]

    semantic = re.findall(
        r"<\|bicodec_semantic_(\d+)\|>",
        decoded
    )

    global_ids = re.findall(
        r"<\|bicodec_global_(\d+)\|>",
        decoded
    )

    if not semantic or not global_ids:
        raise RuntimeError("Model did not generate valid audio tokens.")

    semantic_ids = torch.tensor(
        [int(x) for x in semantic]
    ).long().unsqueeze(0)

    global_token_ids = torch.tensor(
        [int(x) for x in global_ids]
    ).long().unsqueeze(0).unsqueeze(0)

    wav = audio_tokenizer.detokenize(
        global_token_ids.to(device).squeeze(0),
        semantic_ids.to(device),
    )

    return np.asarray(wav, dtype=np.float32)


def generate_wav_bytes(text: str):
    waveform = generate_speech(text)

    sample_rate = audio_tokenizer.config["sample_rate"]

    buffer = io.BytesIO()

    sf.write(
        buffer,
        waveform,
        sample_rate,
        format="WAV"
    )

    buffer.seek(0)

    return buffer
