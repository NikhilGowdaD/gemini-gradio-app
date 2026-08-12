import os
from google import genai
import gradio as gr
from google.genai import types

client=genai.Client(api_key = os.getenv ("AQ.Ab8RN6ISmPU9VrfqHTUavqIeJ71aTW_ppeKGrAbVQWByWGbKfQ"))

personalities = {
    "tutor": """
    Act as an expert AI tutor.
    Explain concepts in a simple, beginner-friendly way.
    Break difficult topics into small steps.
    Use practical examples, analogies, and code when useful.
    Focus on helping the student understand the concept clearly.
    """,

    "engineer": """
    Act as an experienced software engineer.
    Give technically accurate and practical answers.
    Provide clean code, best practices, debugging guidance,
    and step-by-step technical solutions.
    Explain why each approach is used.
    """,

    "friendly": """
    Act as a friendly and supportive AI assistant.
    Explain concepts in simple and easy-to-understand language.
    Keep the conversation natural, encouraging, and engaging.
    Use examples and simple analogies when helpful.
    Avoid unnecessary technical jargon.
    """
}

def study_assistant(question, persona):
    system_prompt = personalities[persona]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt
        ),
        contents=question
    )

    return response.text

demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox(
            lines=4,
            placeholder="Ask a question...",
            label="Question"
        ),
        gr.Radio(
            choices=list(personalities.keys()),
            value="tutor",
            label="Personality"
        )
    ],
    outputs=gr.Textbox(
        lines=10,
        label="Explanation"
    ),
    title="Study Assistant",
    description="Ask a question and get an answer from your AI study assistant with a chosen personality."
)

demo.launch(debug = True)

