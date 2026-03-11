import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='AI Privacy Guard', version='1.0.0')

PATTERNS = {
    'email': r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    'ssn': r'\d{3}-\d{2}-\d{4}',
    'phone': r'(?:\+1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4})',
    'payment_card': r'(?:\d[ -]*?){13,16}',
}

class PromptRequest(BaseModel):
    prompt: str

@app.get('/')
def root():
    return {'message': 'AI Privacy Guard is running.'}

@app.post('/inspect')
def inspect(request: PromptRequest):
    redacted = request.prompt
    findings = []
    score = 0
    for label, pattern in PATTERNS.items():
        matches = re.findall(pattern, request.prompt)
        if matches:
            findings.append({'type': label, 'matches': matches, 'count': len(matches)})
            redacted = re.sub(pattern, f'[{label.upper()}_REDACTED]', redacted)
            score += 25 if label in {'ssn', 'payment_card'} else 10

    risk_level = 'high' if score >= 30 else 'medium' if score >= 10 else 'low'
    guidance = []
    if findings:
        guidance.append('Route through approved AI gateway with logging and minimization controls.')
        guidance.append('Remove direct identifiers before external model use.')
    else:
        guidance.append('No obvious PII detected by baseline patterns.')

    return {
        'original_prompt': request.prompt,
        'redacted_prompt': redacted,
        'findings': findings,
        'risk_score': min(score, 100),
        'risk_level': risk_level,
        'guidance': guidance,
    }
