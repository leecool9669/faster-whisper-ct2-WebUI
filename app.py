# -*- coding: utf-8 -*-
"""Faster-Whisper Large-V3-Turbo 语音识别 WebUI 演示（不加载真实模型）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：Faster-Whisper Large-V3-Turbo 已就绪（演示模式，未加载真实权重）"


def fake_transcribe(audio_path):
    """模拟语音转写结果，仅用于界面展示。"""
    if audio_path is None:
        return "请先上传或录制音频文件。", ""
    return (
        "[演示] 转写结果（未加载真实模型）：\n\n"
        "[0.00s -> 2.50s] 这是模拟的语音识别结果。\n"
        "[2.50s -> 5.00s] 实际使用时可加载 faster-whisper 模型进行转写。",
        "这是模拟的语音识别结果。实际使用时可加载 faster-whisper 模型进行转写。",
    )


def build_ui():
    with gr.Blocks(title="Faster-Whisper Large-V3-Turbo WebUI") as demo:
        gr.Markdown("## Faster-Whisper Large-V3-Turbo 语音识别 · WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示 Whisper Large-V3-Turbo（CTranslate2 格式）的典型使用流程，"
            "包括模型加载状态与音频转写结果的可视化展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("音频转写"):
                gr.Markdown("上传或录制音频，模型将输出带时间戳的转写文本。")
                audio_in = gr.Audio(
                    label="上传或录制音频",
                    type="filepath",
                    sources=["upload", "microphone"],
                )
                transcribe_btn = gr.Button("开始转写（演示）")
                full_out = gr.Textbox(
                    label="转写结果（带时间戳）",
                    lines=8,
                    interactive=False,
                )
                text_out = gr.Textbox(
                    label="纯文本",
                    lines=3,
                    interactive=False,
                )
                transcribe_btn.click(
                    fn=fake_transcribe,
                    inputs=[audio_in],
                    outputs=[full_out, text_out],
                )

        gr.Markdown(
            "---\n*说明：当前为轻量级演示界面，未实际下载与加载 Faster-Whisper Large-V3-Turbo 模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7860, share=False)


if __name__ == "__main__":
    main()
