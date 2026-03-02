from transformers import pipeline, BertTokenizer, BertForSequenceClassification

try:
    print("Loading model...")
    # Use a small model to avoid huge downloads if possible, or just mock it.
    # But to be safe, let's just try to init pipeline with a string model name if possible, 
    # or just catch the specific argument error before model loading if it validates args first.
    # Actually, pipeline validates args.
    
    # We'll use the exact code from the user, but maybe mock the model to save time/bandwidth 
    # if we can, but 'yiyanghkust/finbert-tone' is specific.
    # Let's just try with a default task and see if it accepts truncation.
    
    nlp = pipeline(
        "sentiment-analysis",
        truncation=True,
        max_length=512
    )
    print("Success")
except Exception as e:
    print(f"Caught error: {e}")
