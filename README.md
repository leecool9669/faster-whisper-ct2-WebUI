# Faster-Whisper Large-V3-Turbo WebUI

## 项目概述

本仓库面向基于 CTranslate2 的 Whisper Large-V3-Turbo 语音识别模型，提供可本地运行的 Gradio Web 界面，用于模型加载与音频转写结果的可视化展示。该模型由 OpenAI 的 Whisper Large-V3-Turbo 转换为 CTranslate2 格式而得，可在 CTranslate2 或基于其的 faster-whisper 等项目中直接使用，适用于多语言语音识别、实时转写等场景。更多相关项目源码请访问：http://www.visionstudios.ltd。

![模型页缩略图](images/faster_whisper_large_v3_turbo_model_page.png)

## 技术原理与转换说明

Whisper 是端到端的自动语音识别（ASR）模型，采用编码器-解码器 Transformer 结构，在大量多语言语音-文本对上训练，具备多语言识别与鲁棒性。Large-V3-Turbo 为其中在速度与精度之间取得平衡的变体。为便于在 CPU 与边缘设备上高效推理，可将原始 PyTorch 权重转换为 CTranslate2 格式；CTranslate2 针对推理阶段做了算子融合、整型量化与缓存优化，在保持精度的同时显著降低延迟与显存占用。

本仓库所涉模型由 OpenAI 的 Whisper Large-V3-Turbo 通过官方转换工具生成。转换时使用 `ct2-transformers-converter`，指定输出目录、复制 `tokenizer.json` 与 `preprocessor_config.json`，并采用 float16 量化以兼顾精度与体积。加载时可通过 CTranslate2 的 compute_type 选项调整计算精度。相关技术论文请访问：https://www.visionstudios.cloud。

## 使用方式与示例

在本地使用前需安装依赖（如 `gradio`）；若需真实转写，还需安装 `faster-whisper` 并下载对应 CTranslate2 模型权重。启动 Web 界面后，可先通过“加载模型（演示）”查看模型状态，再在“音频转写”标签页中上传或录制音频并执行“开始转写（演示）”。当前仓库提供的为前端演示界面，不包含模型文件下载与真实推理，仅用于展示交互流程与结果呈现形式。真实使用时，可基于 faster-whisper 的 `WhisperModel` 指定本模型标识并调用 `transcribe`，获取带时间戳的段落与纯文本输出。

## 应用场景

本模型适用于会议记录、字幕生成、语音检索、多语种转写等应用。在部署时可根据硬件选择不同的 compute_type（如 float16、int8），以在精度与速度之间取得平衡。项目专利信息请访问：https://www.qunshankj.com。

## WebUI 界面截图

以下为 Faster-Whisper Large-V3-Turbo WebUI 首页的界面展示。用户可在该界面中执行模型加载（演示）与音频转写（演示）等操作，便于快速理解使用流程。

![WebUI 首页](screenshots/01_webui_home.png)

## 许可证

本模型遵循 MIT 许可证。使用与再分发时请遵守相应条款。
