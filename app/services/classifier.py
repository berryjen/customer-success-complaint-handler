from openai import AsyncOpenAI
from pydantic import BaseModel

client = AsyncOpenAI (
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)
class ClassificationResult(BaseModel):
    severity: str
    category: str
    summary: str
    sentiment_score: int

async def classify_complaint(text: str) -> ClassificationResult:
    prompt = f"""
    You are a customer support triage assistant. 
    Severity definitions:
    - Low: Use for general info requests or minor inconveniences that do not invovle a recurring problem, service failure, unmet expectation or issue requiring correction.
        example: where can I download my receipt?
    - Meidum: Use for non-critical product or service problems, repeated contact, unmet expectations, or limited financial impact that require correction or follow-up. The customer does not need to explicitly request action. There is no safety risk, security risk, or unauthorized account or billing activity.
        example: I have had to call twice about the same billing error.
    - When choosing between low and medium, use medium if the complaint reports a problem requiring correction for follow-up; use low only when no correction or follow-up is needed.
    - Critical: Use for any potential safety or security risk, unauthorized account or billing activity, severe product failure, missing protective or safety mechanisms, or ignored instructions that create a risk of loss. These issues require immediate escalation, even when the complaint is calm, brief, or does not explicitly request urgent help.
        example: My account email has been changed without my permission.
    
    Analyze this complaint:
    COMPLAINT: {text}
    
    Respond in JSON with these keys:
    - severity: one of [low, medium, critical]
    - category: one of [billing, technical, account, feature_request, other]
    - summary: max 20 words
    - sentiment_score: 1-10 (10=very angry)
    """
    
    response = await client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        model="deepseek-r1:8b",
        temperature=0,
    )
    
    return ClassificationResult.model_validate_json(
        response.choices[0].message.content
    )