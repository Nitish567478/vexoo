class KnowledgeChunk:
    def __init__(self, raw_text):
        self.raw_text = raw_text
        self.summary = self.summarize(raw_text)
        self.category = self.classify(raw_text)
        self.keywords = self.extract_keywords(raw_text)

    def summarize(self, text):
        return " ".join(text.split(".")[:2])

    def classify(self, text):
        text = text.lower()
        if any(word in text for word in ["math", "calculate", "equation"]):
            return "Math"
        elif any(word in text for word in ["law", "legal", "contract"]):
            return "Legal"
        return "General"

    def extract_keywords(self, text):
        words = list(set(text.lower().split()))
        return words[:10]