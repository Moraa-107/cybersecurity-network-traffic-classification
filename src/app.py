"""Gradio demo for the network-traffic classifier.

Run from the repository root:
    python src/app.py
"""
from pathlib import Path

import gradio as gr
import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "best_model.joblib"
model = joblib.load(MODEL_PATH)


def make_prediction(src_port, dst_port, protocol, bytes_sent, bytes_received, is_internal_traffic):
    row = pd.DataFrame([{
        "src_port": src_port,
        "dst_port": dst_port,
        "protocol": str(protocol).upper(),
        "bytes_sent": bytes_sent,
        "bytes_received": bytes_received,
        "is_internal_traffic": str(int(str(is_internal_traffic).lower() in ("true", "1"))),
    }])
    pred = int(model.predict(row)[0])
    return "⚠️ ATTACK (suspicious traffic)" if pred == 1 else "✅ BENIGN (normal traffic)"


demo = gr.Interface(
    fn=make_prediction,
    inputs=[
        gr.Number(label="Source Port", value=50000),
        gr.Number(label="Destination Port", value=443),
        gr.Dropdown(choices=["TCP", "UDP", "ICMP"], value="TCP", label="Protocol"),
        gr.Number(label="Bytes Sent", value=1200),
        gr.Number(label="Bytes Received", value=3400),
        gr.Dropdown(choices=["True", "False"], value="False", label="Is Internal Traffic"),
    ],
    outputs=gr.Textbox(label="Prediction"),
    title="Cybersecurity Traffic Detector",
    description="Enter network connection details to classify the traffic as benign or attack.",
)

if __name__ == "__main__":
    demo.launch()
