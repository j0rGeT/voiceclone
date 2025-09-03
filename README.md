# AI声音克隆系统

基于Coqui TTS的智能语音克隆系统，可以通过上传参考音频来克隆任何人的声音，并生成指定文本的语音。

## 功能特点

- 🎙️ **高质量声音克隆**：基于XTTS v2模型，支持高质量的声音克隆
- 🌍 **多语言支持**：支持17种语言的语音合成
- 🖥️ **友好界面**：基于Gradio的Web界面，操作简单直观  
- ⚡ **快速处理**：优化的音频预处理流程
- 📱 **跨平台**：支持Windows、macOS、Linux

## 安装说明

### 1. 环境要求

- Python 3.8+
- 推荐使用CUDA GPU（可选，但能显著提升速度）

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 首次运行（模型下载）

首次运行时，系统会自动下载XTTS v2模型（约1.8GB），请确保网络连接稳定。

## 使用方法

### 方式一：Web界面（推荐）

```bash
python gradio_app.py
```

启动后访问：http://localhost:7860

### 方式二：命令行

```python
from voice_cloner import VoiceCloner

cloner = VoiceCloner()
output_path = cloner.clone_voice(
    reference_audio_path="reference.wav",
    text="你好，这是克隆的声音！",
    language="zh-cn"
)
```

## 支持的语言

| 语言 | 代码 | 语言 | 代码 |
|------|------|------|------|
| 中文 | zh-cn | 英语 | en |
| 西班牙语 | es | 法语 | fr |
| 德语 | de | 意大利语 | it |
| 葡萄牙语 | pt | 波兰语 | pl |
| 土耳其语 | tr | 俄语 | ru |
| 荷兰语 | nl | 捷克语 | cs |
| 阿拉伯语 | ar | 繁体中文 | zh-tw |
| 日语 | ja | 匈牙利语 | hu |
| 韩语 | ko |  |  |

## 使用建议

### 参考音频要求
- **时长**：5-30秒（推荐10-15秒）
- **质量**：清晰的人声，无背景噪音
- **格式**：WAV, MP3, M4A, FLAC
- **内容**：自然说话，避免歌唱或特殊音效

### 最佳实践
- 使用高质量的录音设备
- 在安静环境中录制参考音频
- 确保参考音频中只有目标说话人的声音
- 选择与目标文本匹配的语言

## 技术架构

- **核心引擎**：Coqui TTS (XTTS v2)
- **音频处理**：librosa, soundfile
- **深度学习**：PyTorch
- **用户界面**：Gradio
- **语音特征提取**：基于Transformer的编码器

## API参考

### VoiceCloner类

#### `__init__()`
初始化声音克隆器

#### `clone_voice(reference_audio_path, text, language="zh-cn", output_path=None)`
克隆声音并生成语音

**参数：**
- `reference_audio_path`: 参考音频文件路径
- `text`: 要生成的文本
- `language`: 语言代码
- `output_path`: 输出文件路径（可选）

**返回：**
- 生成的音频文件路径

#### `batch_clone(reference_audio_path, texts, language="zh-cn", output_dir="./outputs")`
批量克隆声音

## 故障排除

### 常见问题

1. **模型下载失败**
   - 检查网络连接
   - 使用VPN或更换网络环境

2. **CUDA内存不足**
   - 减少批处理大小
   - 使用CPU模式：设置CUDA_VISIBLE_DEVICES=""

3. **音频质量差**
   - 检查参考音频质量
   - 确保音频清晰无噪音

4. **生成速度慢**
   - 使用GPU加速
   - 减少文本长度

## 注意事项

⚠️ **重要提醒：**
- 请仅用于合法和道德的目的
- 获得音频所有者的明确同意
- 遵守当地法律法规
- 不要用于欺诈或误导他人

## 许可证

本项目仅供学习和研究使用。请遵守相关法律法规和道德准则。

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。