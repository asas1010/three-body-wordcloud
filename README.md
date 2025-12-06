# Three Body Problem Word Cloud Generator

This project generates a heart-shaped word cloud from the novel "Three Body Problem" (三体) using Python. It employs advanced natural language processing techniques including Chinese segmentation (jieba) and Part-of-Speech (POS) tagging to filter out irrelevant words and highlight core concepts.

## Features

- **Chinese Word Segmentation**: Uses `jieba` for accurate tokenization.
- **Smart Filtering**: Automatically identifies and removes non-noun high-frequency words (verbs, adverbs, etc.) to improve data quality.
- **Custom Masking**: Generates a heart-shaped word cloud with a contour.
- **Visual Customization**: Configurable fonts, colors, and sizes.

## Requirements

- Python 3.6+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/three-body-wordcloud.git
   cd three-body-wordcloud
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place your text file in `data/three_body.txt` (A sample is provided).
2. Run the script:
   ```bash
   python generate_wordcloud.py
   ```
3. The output image will be saved as `wordcloud.png`.

## Project Structure

```
.
├── data/
│   └── three_body.txt    # Input text file
├── generate_wordcloud.py # Main script
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── wordcloud.png         # Generated output
```

## License

MIT
