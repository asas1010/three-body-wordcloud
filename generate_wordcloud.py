import os
import jieba
import jieba.posseg as pseg
from wordcloud import WordCloud
from collections import Counter
import numpy as np
from PIL import Image, ImageDraw
import matplotlib.pyplot as plt


class WordCloudGenerator:
    """
    A class to generate word clouds from text files with advanced filtering and masking.
    """

    def __init__(self, text_path, font_path, output_path="wordcloud.png"):
        """
        Initialize the generator with file paths.

        Args:
            text_path (str): Path to the input text file.
            font_path (str): Path to the font file (TrueType).
            output_path (str): Path where the output image will be saved.
        """
        self.text_path = text_path
        self.font_path = font_path
        self.output_path = output_path
        self.base_stopwords = {
            "的", "了", "在", "是", "我", "有", "和", "就",
            "不", "人", "都", "一", "一个", "上", "也", "很",
            "到", "说", "要", "去", "你", "会", "着", "没有",
            "看", "好", "自己", "这", "那", "我们", "他", "她",
            "它", "她们", "他们", "之", "与", "及", "等", "或",
            "但", "而", "更", "被", "让", "给", "从", "向",
            "对", "能", "可以", "将", "来", "做", "想", "看到",
            "听", "问", "什么", "怎么", "哪里", "为什么", "因为",
            "所以", "但是", "如果", "虽然", "地", "得", "啊",
            "呀", "哦", "嗯", "吧", "呢", "吗", "把",
            "现在", "可能", "就是", "不是", "这个", "那个", "这种", "那种",
            "已经", "还是", "只是", "这样", "那样", "这些", "那些",
            "这里", "那里", "之后", "之前", "所以", "因为", "而且",
            "其实", "应该", "有些", "一些", "一点", "一下", "时候",
            "然后", "于是", "只有", "只要", "甚至", "还是"
        }

    def log(self, message):
        """Print log messages."""
        print(f"[LOG] {message}")

    def create_heart_mask(self, width=1000, height=1000):
        """
        Generate a heart-shaped mask using mathematical formulas.

        Args:
            width (int): Width of the mask.
            height (int): Height of the mask.

        Returns:
            np.array: The generated mask as a numpy array.
        """
        self.log("Generating heart-shaped mask...")
        img = Image.new('RGB', (width, height), "white")
        draw = ImageDraw.Draw(img)

        cx, cy = width // 2, height // 2
        scale = min(width, height) / 35

        points = []
        for t in np.linspace(0, 2 * np.pi, 1000):
            x = 16 * np.sin(t)**3
            y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
            px = cx + x * scale
            py = cy - y * scale
            points.append((px, py))

        draw.polygon(points, fill="black")
        return np.array(img)

    def process_text(self):
        """
        Read file, perform tokenization, POS tagging, and frequency analysis.

        Returns:
            dict: A dictionary of {word: frequency} after filtering.
        """
        if not os.path.exists(self.text_path):
            self.log(f"Error: File not found at {self.text_path}")
            return None

        self.log("Reading file...")
        with open(self.text_path, "r", encoding="utf-8") as f:
            text = f.read()

        self.log("Performing frequency analysis and POS tagging...")
        words_flags = pseg.cut(text)

        word_counts = Counter()
        word_flags = {}

        count = 0
        for w, f in words_flags:
            if len(w.strip()) < 2:
                continue
            word_counts[w] += 1
            if w not in word_flags:
                word_flags[w] = f
            count += 1
            if count % 100000 == 0:
                self.log(f"Processed {count} tokens...")

        # Filter stopwords based on Top 10% frequency analysis
        sorted_words = word_counts.most_common()
        top_10_percent = int(len(sorted_words) * 0.1)
        top_candidates = sorted_words[:top_10_percent]

        added_stopwords = set()
        self.log("Screening top 10% words for stopword expansion...")

        for word, freq in top_candidates:
            if word in self.base_stopwords:
                continue
            
            flag = word_flags.get(word, 'x')
            # Keep Nouns (n, nr, ns...)
            if not flag.startswith('n'):
                added_stopwords.add(word)

        self.log(f"Identified {len(added_stopwords)} new stopwords.")
        final_stopwords = self.base_stopwords.union(added_stopwords)

        final_freq_dict = {
            word: freq for word, freq in word_counts.items()
            if word not in final_stopwords
        }
        return final_freq_dict

    def generate(self):
        """Execute the full generation process."""
        frequencies = self.process_text()
        if not frequencies:
            return

        self.log("Generating word cloud...")
        mask = self.create_heart_mask()

        try:
            wc = WordCloud(
                font_path=self.font_path,
                background_color="white",
                max_words=300,
                max_font_size=100,
                mask=mask,
                contour_width=3,
                contour_color='pink'
            ).generate_from_frequencies(frequencies)

            wc.to_file(self.output_path)
            self.log(f"Word cloud saved to {self.output_path}")
        except Exception as e:
            self.log(f"Error generating word cloud: {e}")


if __name__ == "__main__":
    # Paths are relative to the script location
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_PATH = os.path.join(BASE_DIR, "data", "three_body.txt")
    
    # Try to find a system font if specific one is not set, 
    # but here we use the one we know exists on Windows for Chinese support.
    FONT_PATH = r"C:\Windows\Fonts\simhei.ttf" 
    
    # Check if custom data exists, otherwise use sample
    if not os.path.exists(DATA_PATH):
        print(f"Warning: {DATA_PATH} not found. Please place your text file there.")
    else:
        generator = WordCloudGenerator(DATA_PATH, FONT_PATH)
        generator.generate()
