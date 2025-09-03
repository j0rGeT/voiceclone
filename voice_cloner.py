import os
import torch
import librosa
import soundfile as sf
import numpy as np
from TTS.api import TTS
from TTS.tts.configs.xtts_config import XttsConfig
from TTS.tts.models.xtts import Xtts
import tempfile
import warnings
warnings.filterwarnings("ignore")

# 修复PyTorch 2.6兼容性问题
# 添加TTS相关的安全全局变量
torch.serialization.add_safe_globals([
    XttsConfig,
    # 添加其他可能需要的TTS相关类
])

# 或者使用猴子补丁方式修复torch.load的weights_only默认值
original_torch_load = torch.load
def patched_torch_load(*args, **kwargs):
    # 如果没有指定weights_only，设置为False以保持兼容性
    if 'weights_only' not in kwargs:
        kwargs['weights_only'] = False
    return original_torch_load(*args, **kwargs)
torch.load = patched_torch_load

class VoiceCloner:
    def __init__(self):
        """初始化声音克隆器"""
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"使用设备: {self.device}")
        
        # 初始化XTTS模型 (支持voice cloning)
        self.model_name = "tts_models/multilingual/multi-dataset/xtts_v2"
        self.tts = None
        self._load_model()
    
    def _load_model(self):
        """加载TTS模型"""
        try:
            print("正在加载XTTS v2模型...")
            self.tts = TTS(self.model_name).to(self.device)
            print("模型加载完成!")
        except Exception as e:
            print(f"模型加载失败: {e}")
            raise
    
    def preprocess_audio(self, audio_path, target_sr=22050, max_duration=30):
        """
        预处理音频文件
        
        Args:
            audio_path: 音频文件路径
            target_sr: 目标采样率
            max_duration: 最大音频长度（秒）
        
        Returns:
            处理后的音频文件路径
        """
        try:
            # 加载音频
            audio, sr = librosa.load(audio_path, sr=target_sr)
            
            # 限制音频长度
            if len(audio) > target_sr * max_duration:
                audio = audio[:target_sr * max_duration]
            
            # 音频标准化
            audio = librosa.util.normalize(audio)
            
            # 保存处理后的音频到临时文件
            temp_audio_path = tempfile.mktemp(suffix='.wav')
            sf.write(temp_audio_path, audio, target_sr)
            
            return temp_audio_path
        
        except Exception as e:
            print(f"音频预处理失败: {e}")
            raise
    
    def clone_voice(self, reference_audio_path, text, language="zh-cn", output_path=None):
        """
        克隆声音并生成指定文本的语音
        
        Args:
            reference_audio_path: 参考音频文件路径
            text: 要生成的文本
            language: 语言代码 ("zh-cn", "en", "es", "fr", etc.)
            output_path: 输出文件路径，如果为None则使用临时文件
        
        Returns:
            生成的音频文件路径
        """
        try:
            # 预处理参考音频
            processed_audio_path = self.preprocess_audio(reference_audio_path)
            
            # 如果没有指定输出路径，使用临时文件
            if output_path is None:
                output_path = tempfile.mktemp(suffix='.wav')
            
            print(f"正在克隆声音并生成语音...")
            print(f"参考音频: {reference_audio_path}")
            print(f"生成文本: {text}")
            print(f"语言: {language}")
            
            # 使用XTTS进行voice cloning
            self.tts.tts_to_file(
                text=text,
                speaker_wav=processed_audio_path,
                language=language,
                file_path=output_path
            )
            
            # 清理临时文件
            if os.path.exists(processed_audio_path):
                os.remove(processed_audio_path)
            
            print(f"语音生成完成: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"声音克隆失败: {e}")
            raise
    
    def batch_clone(self, reference_audio_path, texts, language="zh-cn", output_dir="./outputs"):
        """
        批量克隆声音
        
        Args:
            reference_audio_path: 参考音频文件路径
            texts: 文本列表
            language: 语言代码
            output_dir: 输出目录
        
        Returns:
            生成的音频文件路径列表
        """
        os.makedirs(output_dir, exist_ok=True)
        output_paths = []
        
        for i, text in enumerate(texts):
            output_path = os.path.join(output_dir, f"cloned_voice_{i+1}.wav")
            try:
                result_path = self.clone_voice(reference_audio_path, text, language, output_path)
                output_paths.append(result_path)
                print(f"完成 {i+1}/{len(texts)}")
            except Exception as e:
                print(f"批量处理第{i+1}项失败: {e}")
        
        return output_paths

def main():
    """主函数示例"""
    cloner = VoiceCloner()
    
    # 示例使用
    reference_audio = "test.m4a"  # 替换为实际的参考音频路径
    text_to_generate = "你好，这是使用AI技术克隆的声音。"
    
    if os.path.exists(reference_audio):
        try:
            output_path = cloner.clone_voice(reference_audio, text_to_generate, "zh-cn", output_path="./outputs/test_output.wav")
            print(f"成功生成克隆语音: {output_path}")
        except Exception as e:
            print(f"声音克隆失败: {e}")
    else:
        print(f"参考音频文件不存在: {reference_audio}")
        print("请提供有效的音频文件路径。")

if __name__ == "__main__":
    main()