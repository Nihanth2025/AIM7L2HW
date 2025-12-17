import os
import time
from google import genai
from google.genai import types
import config
from colorama import Fore, Style



def generate_response(prompt, temperature=0.5):
    try:
        client = genai.Client(api_key=config.GEMINI_API_KEY)

        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)],
            )
        ]

        generate_content_config = types.GenerateContentConfig(
            temperature=temperature,
            response_mime_type="text/plain",
            max_output_tokens=400
        )

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=contents,
            config=generate_content_config,
        )

        return response.text

    except Exception as e:
        return f"Error generating response: {str(e)}"



def temperature_prompt_activity():
    print("=" * 80)
    print(Fore.GREEN + "ADVANCED PROMPT ENGINEERING: TEMPERATURE & INSTRUCTION-BASED PROMPTS" + Style.RESET_ALL)
    print("=" * 80)

    print(Fore.RED + "\nIn this activity, we'll explore:" + Style.RESET_ALL)
    print(Fore.YELLOW + "1. How temperature affects AI creativity and randomness" + Style.RESET_ALL)
    print(Fore.CYAN + "2. How instruction-based prompts can control AI outputs" + Style.RESET_ALL)

    print("\n" + "-" * 40)
    print(Fore.GREEN + "PART 1: Temperature Exploration" + Style.RESET_ALL)
    print("-" * 40)

    base_prompt = input(
        Fore.RED + "\nEnter a creative prompt (e.g., 'Write a short story about a robot learning to paint'): "
        + Style.RESET_ALL
    )

    print(Fore.YELLOW + "\nGenerating responses with different temperature settings..." + Style.RESET_ALL)

    print(Fore.CYAN + "\n--- LOW TEMPERATURE (0.1) — MORE DETERMINISTIC ---" + Style.RESET_ALL)
    print(generate_response(base_prompt, temperature=0.1))
    time.sleep(1)

    print(Fore.GREEN + "\n--- MEDIUM TEMPERATURE (0.5) — BALANCED ---" + Style.RESET_ALL)
    print(generate_response(base_prompt, temperature=0.5))
    time.sleep(1)

    print(Fore.RED + "\n--- HIGH TEMPERATURE (0.9) — MORE RANDOM / CREATIVE ---" + Style.RESET_ALL)
    print(generate_response(base_prompt, temperature=0.9))

    print("\n" + "-" * 40)
    print(Fore.YELLOW + "PART 2: INSTRUCTION-BASED PROMPTS" + Style.RESET_ALL)
    print("-" * 40)

    topic = input(
        Fore.GREEN + "\nChoose a topic (e.g., 'climate change', 'space exploration'): "
        + Style.RESET_ALL
    )

    instructions = [
        f"Summarize the key facts about {topic} in 3–4 sentences.",
        f"Explain {topic} as if I'm a 10-year-old child.",
        f"Write a pros and cons list about {topic}.",
        f"Create a fictional news headline from the year 2050 about {topic}."
    ]

    for i, instruction in enumerate(instructions, 1):
        print(Fore.YELLOW + f"\n--- INSTRUCTION {i} ---" + Style.RESET_ALL)
        print(generate_response(instruction, temperature=0.7))
        time.sleep(1)

    print("\n" + "-" * 40)
    print(Fore.CYAN + "PART 3: CREATE YOUR OWN INSTRUCTION-BASED PROMPT" + Style.RESET_ALL)
    print("-" * 40)

    custom_instruction = input(Fore.GREEN + "\nEnter your instruction-based prompt: " + Style.RESET_ALL)

    try:
        cust_temp = float(input(Fore.RED + "\nSet a temperature (0.1 to 1.0): " + Style.RESET_ALL))
        if not 0.1 <= cust_temp <= 1.0:
            print("Invalid temperature. Using default 0.7.")
            cust_temp = 0.7
    except ValueError:
        print("Invalid input. Using default temperature 0.7.")
        cust_temp = 0.7

    print(Fore.YELLOW + f"\n--- YOUR CUSTOM PROMPT (Temperature = {cust_temp}) ---" + Style.RESET_ALL)
    print(generate_response(custom_instruction, temperature=cust_temp))

    print("\n" + "-" * 40)
    print(Fore.CYAN + "REFLECTION QUESTIONS" + Style.RESET_ALL)
    print("-" * 40)
    print(Fore.GREEN + "1. How did changing the temperature affect creativity and consistency?" + Style.RESET_ALL)
    print(Fore.GREEN + "2. Which instruction produced the most useful result? Why?" + Style.RESET_ALL)
    print(Fore.GREEN + "3. How would you use temperature control in real-world applications?" + Style.RESET_ALL)
    print(Fore.GREEN + "4. What patterns did you notice in instruction-based prompts?" + Style.RESET_ALL)



def generate_streaming_response(prompt, temperature=0.5):
    try:
        client = genai.Client(api_key=config.GEMINI_API_KEY)

        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)],
            )
        ]

        generate_content_config = types.GenerateContentConfig(
            temperature=temperature,
            response_mime_type="text/plain",
            max_output_tokens=400
        )

        print(Fore.RED + "\nStreaming response (press Ctrl+C to stop):\n" + Style.RESET_ALL)

        for chunk in client.models.generate_content_stream(
            model="gemini-1.5-flash",
            contents=contents,
            config=generate_content_config
        ):
            if chunk.text:
                print(chunk.text, end="")

        print("\n")

    except Exception as e:
        print(f"\nError generating streaming response: {str(e)}")


if __name__ == "__main__":
    temperature_prompt_activity()

    print("\n" + "-" * 40)
    print(Fore.YELLOW + "BONUS: STREAMING RESPONSES" + Style.RESET_ALL)
    print("-" * 40)

    choice = input(Fore.CYAN + "Would you like to see a streaming response? (y/n): " + Style.RESET_ALL).lower().strip()

    if choice == 'y':
        stream_prompt = input(Fore.GREEN + "\nEnter a prompt for streaming response: " + Style.RESET_ALL)
        generate_streaming_response(stream_prompt, temperature=0.7)
