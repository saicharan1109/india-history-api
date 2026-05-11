"""Minimal FastAPI app serving a one-paragraph overview of Indian history."""

from fastapi import FastAPI

app = FastAPI(
    title="India History",
    description="A short narrative overview of Indian history.",
    version="1.0.0",
)

INDIA_HISTORY_PARAGRAPH = (
    "India’s recorded history stretches back millennia, from the urban sophistication of the "
    "Indus Valley Civilisation through Vedic culture and the rise of major empires including "
    "the Mauryas, Guptas, and regional kingdoms that fostered advances in science, art, and "
    "trade across South and Southeast Asia. Medieval India saw dynasties such as the Cholas, "
    "Delhi Sultanate, and Mughals shape politics, architecture, and plural societies, while "
    "European powers—above all the British East India Company—expanded control until direct "
    "British Crown rule reshaped the economy and sparked nationalist movements. Independence in "
    "1947 partitioned the subcontinent into India and Pakistan and launched the world’s largest "
    "democracy, which has since pursued industrial growth, social reform, and a prominent role "
    "in global affairs while grappling with enduring regional and developmental challenges."
)


@app.get("/")
def root():
    return {
        "title": "History of India",
        "paragraph": INDIA_HISTORY_PARAGRAPH,
    }


@app.get("/history")
def history():
    """Same content as root; handy alias."""
    return {"paragraph": INDIA_HISTORY_PARAGRAPH}
