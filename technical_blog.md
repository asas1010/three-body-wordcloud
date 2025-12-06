# 从零开始：用 Python 制作《三体》心形词云图并上传 GitHub

本文将详细介绍如何使用 Python 结合 `jieba` 和 `wordcloud` 库，对科幻巨著《三体》进行文本分析，生成一张精美的心形词云图，并记录将整个项目上传至 GitHub 的完整流程。

## 一、技术实现

### 1.1 环境准备
首先，我们需要安装几个核心库：
- `jieba`: 最好的 Python 中文分词组件。
- `wordcloud`: 词云生成器。
- `matplotlib`: 绘图库。
- `numpy` & `PIL`: 用于图像和矩阵处理。

安装命令：
```bash
pip install jieba wordcloud matplotlib numpy pillow
```

### 1.2 核心代码逻辑

我们的实现方案不仅仅是简单的分词，还包含了**词性标注**和**智能停用词过滤**，以确保生成的词云只包含有意义的名词。

#### 关键步骤：
1. **读取文本**：加载《三体》小说文本。
2. **分词与标注**：使用 `jieba.posseg` 同时进行分词和词性标注。
3. **频率统计**：统计每个词出现的频率。
4. **智能过滤**：
   - 提取前 10% 的高频词。
   - 自动剔除动词、副词等非实体词汇（如“知道”、“已经”）。
   - 保留名词、人名、地名等核心概念。
5. **生成遮罩**：使用 `numpy` 和 `PIL` 动态绘制一个心形遮罩。
6. **生成词云**：配置字体、颜色、轮廓等参数。

#### 完整代码示例

```python
import jieba.posseg as pseg
from wordcloud import WordCloud
from collections import Counter
import numpy as np
from PIL import Image, ImageDraw

# ... (省略部分导入和配置)

def process_text(self):
    """执行分词、词性标注和词频分析"""
    words_flags = pseg.cut(text)
    # ... 统计词频 ...
    
    # 智能筛选：只保留名词性高频词
    for word, freq in top_candidates:
        flag = word_flags.get(word, 'x')
        if not flag.startswith('n'): # 如果不是名词
            added_stopwords.add(word) # 加入停用词表
            
    return final_freq_dict

def create_heart_mask(self, width=1000, height=1000):
    """使用数学公式生成心形遮罩"""
    img = Image.new('RGB', (width, height), "white")
    draw = ImageDraw.Draw(img)
    # ... 绘制心形多边形 ...
    return np.array(img)
```

### 1.3 可视化优化
为了让词云更具美感，我们使用了 `mask` 参数来指定形状，并添加了粉色的轮廓线：
```python
wc = WordCloud(
    font_path=self.font_path,       # 中文字体路径
    background_color="white",       #以此为底色
    max_words=300,                  # 最大词数
    mask=mask,                      # 心形遮罩
    contour_width=3,                # 轮廓线宽
    contour_color='pink'            # 轮廓颜色
)
```

## 二、数据准备

### 2.1 数据获取
本项目使用《三体》全集作为语料库。你可以从合法的电子书渠道获取 `txt` 格式文件。

### 2.2 预处理
确保文本文件保存为 `UTF-8` 编码，以免出现乱码。将文件重命名为 `three_body.txt` 并放置在项目的 `data/` 目录下。

## 三、GitHub 项目实战

### 3.1 项目结构规范
一个标准的 Python 项目结构如下：

```
three-body-wordcloud/
├── data/
│   └── three_body.txt    # 数据文件
├── generate_wordcloud.py # 主程序
├── requirements.txt      # 依赖列表
├── README.md             # 项目说明文档
├── .gitignore            # Git 忽略配置
└── wordcloud.png         # 结果展示
```

### 3.2 编写 README.md
在 `README.md` 中清晰地描述项目的功能、安装方法和使用步骤（见项目根目录）。

### 3.3 编写 .gitignore
防止将临时文件或敏感环境上传到仓库：
```
__pycache__/
*.pyc
venv/
.idea/
```

### 3.4 初始化与推送

1. **初始化仓库**：
   在项目根目录下打开终端：
   ```bash
   git init
   ```

2. **添加文件**：
   ```bash
   git add .
   ```

3. **提交更改**：
   ```bash
   git commit -m "Initial commit: Add word cloud generator with heart mask"
   ```

4. **推送到远程**（假设你已在 GitHub 创建了仓库）：
   ```bash
   git remote add origin https://github.com/yourusername/three-body-wordcloud.git
   git branch -M main
   git push -u origin main
   ```

## 四、总结
通过结合 NLP 技术和可视化库，我们不仅能够从宏观上把握文学作品的核心元素，还能制作出富有艺术感的图表。这个项目也是练习 Python 文本处理和 GitHub 项目管理的绝佳案例。
