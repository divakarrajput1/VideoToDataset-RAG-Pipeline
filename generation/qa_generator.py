from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_qa(context):
    prompt = f"""
You are a senior AI evaluator creating a GOLDEN dataset for RAG evaluation.

Generate EXACTLY 5 high-quality question-answer pairs.

STRICT REQUIREMENTS (MANDATORY):

1. VIDEO COVERAGE:
   - You MUST include content from ALL FOUR videos.
   - At least ONE question must come from EACH video.
   - The 5th question can be from any video OR combine concepts across videos.

2. QUESTIONS:
   - Must be specific, non-trivial, and require retrieval from the context
   - Must NOT be answerable from general knowledge alone
   - Should target key conceptual explanations (not surface-level definitions)

3. ANSWERS:
   - Must be precise, complete, and grounded ONLY in the provided context
   - Must include specific details (not vague summaries)
   - Avoid generic phrasing

4. SOURCE ATTRIBUTION:
   - Each QA must include:
     - video name
     - approximate timestamp

5. DIVERSITY:
   - Avoid repeating the same concept (e.g., definition of transformers multiple times)
   - Cover different topics like:
     - neural networks
     - transformers
     - deep learning concepts
     - ML vs DL differences

6. OUTPUT FORMAT:

Question 1:
Answer:
Source:

...

7. METHODOLOGY SECTION:
Include:
- How questions were selected
- What they test (retrieval, grounding, reasoning)
- What failure would look like in a RAG system

Context:
{context}
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
