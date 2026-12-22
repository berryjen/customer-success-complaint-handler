#here lives the function that converts the label number (in tests_sample.jsonL) into text categories (in models.py)
# this is the entrace where data is retrieved, import harness, then compare results between jsonL label and result returned from LLM
# print the number of correct classifications
# log telemetry ie) 

import asyncio
import json
from app.services.classifier import classify_complaint

async def evaluate_dataset():
    correct = 0
    total = 0
    LABEL_TO_SEVERITY = {0: "low", 1: "medium", 2: "critical"}
    with open ("tests/tests_sample.jsonL") as file:
        for line in file:
            if not line.strip():
                continue
            sample = json.loads(line)
            expected = LABEL_TO_SEVERITY[sample["label"]]
            result = await classify_complaint(sample["text"])
            predicted = result.severity.strip().lower()
            total +=1
            print(
                f"Expected: {expected} | Predicted: {predicted} |"
                f"Text: {sample['text'].strip()}"
            )
            if predicted == expected:
                correct +=1
    
    print (f"Correct classifications: {correct}/{total} ")

if __name__== "__main__":
    asyncio.run(evaluate_dataset())