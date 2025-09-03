import gradio as gr
import os
import tempfile
import shutil
from voice_cloner import VoiceCloner
import warnings
warnings.filterwarnings("ignore")

class VoiceCloningApp:
    def __init__(self):
        """初始化语音克隆应用"""
        self.cloner = VoiceCloner()
        
    def clone_voice_interface(self, reference_audio, text, language):
        """
        Gradio界面的声音克隆函数
        
        Args:
            reference_audio: 上传的参考音频文件
            text: 要生成的文本
            language: 选择的语言
        
        Returns:
            生成的音频文件路径和状态信息
        """
        try:
            if reference_audio is None:
                return None, "❌ 请上传参考音频文件"
            
            if not text.strip():
                return None, "❌ 请输入要生成的文本"
            
            # 创建临时目录存储输出
            output_dir = tempfile.mkdtemp()
            output_path = os.path.join(output_dir, "cloned_voice.wav")
            
            # 执行声音克隆
            result_path = self.cloner.clone_voice(
                reference_audio_path=reference_audio,
                text=text,
                language=language,
                output_path=output_path
            )
            
            if os.path.exists(result_path):
                return result_path, "✅ 声音克隆成功！"
            else:
                return None, "❌ 声音克隆失败"
                
        except Exception as e:
            return None, f"❌ 错误: {str(e)}"
    
    def create_interface(self):
        """创建Gradio界面"""
        
        # 创建界面
        with gr.Blocks(
            title="AI声音克隆系统",
            theme=gr.themes.Soft(),
            css="""
            .gradio-container {
                max-width: 900px !important;
                margin: auto !important;
            }
            """
        ) as interface:
            
            gr.Markdown(
                """
                # 🎙️ AI声音克隆系统
                
                上传一段参考语音，输入要生成的文字，系统将克隆参考语音的声音特征来生成新的语音。
                
                ## 使用说明：
                1. **上传参考音频**：选择要克隆的声音文件（建议5-30秒，清晰的人声）
                2. **输入文本**：输入您希望用克隆声音说出的内容
                3. **选择语言**：选择文本对应的语言
                4. **生成语音**：点击生成按钮获得克隆的语音
                
                ## 支持的音频格式：
                WAV, MP3, M4A, FLAC
                """
            )
            
            with gr.Row():
                with gr.Column(scale=1):
                    # 输入区域
                    gr.Markdown("### 📤 输入")
                    
                    reference_audio = gr.Audio(
                        label="上传参考音频文件",
                        type="filepath",
                        format="wav"
                    )
                    
                    text_input = gr.Textbox(
                        label="输入要生成的文本",
                        placeholder="请输入要用克隆声音说出的文字...",
                        lines=3,
                        max_lines=5
                    )
                    
                    language_dropdown = gr.Dropdown(
                        label="选择语言",
                        choices=[
                            ("中文", "zh-cn"),
                            ("英语", "en"),
                            ("西班牙语", "es"),
                            ("法语", "fr"),
                            ("德语", "de"),
                            ("意大利语", "it"),
                            ("葡萄牙语", "pt"),
                            ("波兰语", "pl"),
                            ("土耳其语", "tr"),
                            ("俄语", "ru"),
                            ("荷兰语", "nl"),
                            ("捷克语", "cs"),
                            ("阿拉伯语", "ar"),
                            ("中文（繁体）", "zh-tw"),
                            ("日语", "ja"),
                            ("匈牙利语", "hu"),
                            ("韩语", "ko")
                        ],
                        value="zh-cn"
                    )
                    
                    generate_btn = gr.Button(
                        "🎯 生成克隆语音",
                        variant="primary",
                        size="lg"
                    )
                
                with gr.Column(scale=1):
                    # 输出区域
                    gr.Markdown("### 📥 输出")
                    
                    output_audio = gr.Audio(
                        label="生成的克隆语音",
                        type="filepath"
                    )
                    
                    status_text = gr.Textbox(
                        label="状态信息",
                        interactive=False,
                        lines=2
                    )
            
            # 示例区域
            gr.Markdown("### 💡 使用提示")
            gr.Markdown(
                """
                - **音频质量**：参考音频越清晰，克隆效果越好
                - **音频长度**：建议5-30秒，太短可能效果不佳，太长会自动截取
                - **语言匹配**：确保选择的语言与输入文本匹配
                - **处理时间**：根据文本长度，生成可能需要几秒到几十秒
                """
            )
            
            # 事件绑定
            generate_btn.click(
                fn=self.clone_voice_interface,
                inputs=[reference_audio, text_input, language_dropdown],
                outputs=[output_audio, status_text],
                show_progress=True
            )
        
        return interface

def main():
    """主函数"""
    print("正在启动AI声音克隆系统...")
    
    try:
        app = VoiceCloningApp()
        interface = app.create_interface()
        
        print("✅ 系统启动成功！")
        print("🌐 正在启动Web界面...")
        
        interface.launch(
            server_name="0.0.0.0",
            server_port=7860,
            share=True,  # 设置为True可以获得公开链接
            show_error=True,
            debug=True
        )
        
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        raise

if __name__ == "__main__":
    main()