# AI4Label: 基于 Gemini 3 Pro 的长视频智能分析与标注系统

本项目利用 Google 最新的 **Gemini 3 Pro** (或 Gemini 1.5 Pro) 大模型的长上下文（Long Context）和多模态推理能力，实现对长视频（1-2小时）的自动化分析、事件提取和结构化标注。

核心采用 **"One-Shot In-Context Learning" (单样本上下文学习)** 技术：您只需提供一个短视频片段和对应的分析结果（JSON），模型就能“学会”您的分析逻辑，并将其应用到新的长视频中。

## ✨ 核心功能

*   **长视频处理**：支持处理 1-2 小时以上的长视频内容。
*   **示例驱动 (One-Shot)**：无需编写复杂的 Prompt 规则，只需提供一个“视频+JSON”的示例，模型即可自动模仿。
*   **多任务支持**：内置任务注册表系统，可针对不同类型的分析任务（如篮球比赛分析、安全监控检测等）配置不同的 Prompt 和输出路径。
*   **结构化输出**：直接生成标准 JSON 格式，便于后续数据处理或入库。

## 🚀 快速开始

### 1. 环境准备

确保您已安装 Python 3.9+。

```bash
# 1. 克隆项目 (如果您是从 GitHub 下载)
# git clone ...

# 2. 安装依赖
pip install -r requirements.txt
```

### 2. 配置 API Key

本项目依赖 Google Gemini API。

1.  将项目根目录下的 `.env.example` 文件重命名为 `.env`。
2.  在 `.env` 文件中填入您的 API Key：

```ini
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. 准备数据

请在 `data` 目录下准备您的视频文件：

*   **示例数据** (`data/examples/`)：
    *   `example_clip.mp4`: 一个短视频片段（例如 1 分钟），包含您想要提取的典型事件。
    *   `sample_analysis.json`: 对应上述短视频的手工标注结果（作为模型的“教科书”）。
*   **输入数据** (`data/inputs/`)：
    **强烈建议**按照 **"运动项目/赛事名称"** 的目录结构存放视频，以便生成清晰的输出文件结构。
    *   推荐结构：`data/inputs/<运动项目>/<赛事名称>/<视频文件>`
    *   例如：`data/inputs/Football/WorldCup/match_01.mp4`
    *   程序会自动递归扫描该目录下的所有视频。

### 4. 运行分析

默认情况下，运行 `main.py` 将执行 `Understanding_Scoreboard_Single` 任务：

```bash
python src/main.py
```

**输出逻辑说明**：
程序会自动扫描 `data/inputs` 目录下的所有视频文件（支持递归子目录）。输出结果将保存在 `data/outputs` 中，并**完全镜像**输入的目录结构。

例如：
*   输入：`data/inputs/Football/Men/match_01.mp4`
*   输出：`data/outputs/Football/Men/Understanding_Scoreboard_Single_Football_Men_match_01.json`

文件名格式为：`{任务名}_{相对路径}_{原始文件名}.json`。

## 🛠️ 进阶使用：添加自定义任务

本项目设计了灵活的任务注册机制，允许您定义多种不同的分析任务。

1.  打开 `src/task_registry.py`。
2.  在 `get_task_config` 函数中添加新的 `elif` 分支。

**示例：添加一个“篮球分析”任务**

```python
    elif task_name == "basketball":
        output_folder = "basketball_stats"
        prompt = [
            "你是一位专业的篮球数据分析师。",
            "--- 示例视频 ---",
            example_video_file,
            "--- 示例数据 ---",
            f"这是对示例视频的统计数据：\n{json_str}",
            "--- 任务 ---",
            "请分析下面的整场比赛视频，提取所有的三分球投射事件。",
            target_video_file,
            "请以 JSON 格式输出。"
        ]
        return prompt, output_folder
```

3.  修改 `src/main.py` 中的调用代码，指定新的任务名称：

```python
# src/main.py 最后一行
analyze_video_with_example(..., task_name="basketball")
```

## 📂 项目结构

```
AI4label/
├── data/
│   ├── examples/          # 存放示例视频和参考 JSON
│   ├── inputs/            # 存放待分析的长视频
│   └── outputs/           # 自动生成的分析结果（按任务分类）
├── src/
│   ├── main.py            # 主程序入口
│   ├── task_registry.py   # 任务注册表（定义 Prompt 和任务类型）
│   └── utils.py           # 通用工具（文件上传、状态轮询）
├── .env                   # 环境变量配置文件
├── requirements.txt       # Python 依赖列表
└── README.md              # 项目说明文档
```

## ⚠️ 注意事项

*   **Token 消耗**：处理长视频会消耗较多 Token。建议先用较短的视频（如 5-10 分钟）进行测试，确认 Prompt 效果后再处理 1-2 小时的视频。
*   **模型版本**：代码默认配置为 `gemini-1.5-pro-002`。如果您的账号有权限访问 `gemini-3-pro`，请在 `src/main.py` 中修改 `model_name` 以获得更强的推理能力。
*   **网络环境**：请确保您的运行环境可以访问 Google Generative AI API 服务。
