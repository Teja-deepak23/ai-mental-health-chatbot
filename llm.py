from openai import OpenAI
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_llm_response(user_text, emotion):
    try:
        prompt = f"""
        The user is feeling {emotion}.
        Respond in a supportive, calm, and empathetic way.
        Keep it short and human-like.

        User: {user_text}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a kind mental health support assistant."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("ERROR:", e)
        return "Sorry, I couldn't generate a response right now."