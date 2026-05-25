from ai.ollama_client import ask_ollama


def enhance_prompt(user_prompt):

    system_prompt = f"""
    Improve this image generation prompt.
    Make it detailed and cinematic.

    Prompt:
    {user_prompt}
    """

    result = ask_ollama(system_prompt)

    return result.strip()


def parse_edit_instruction(user_instruction):

    instruction = user_instruction.lower()

    if "remove" in instruction:
        return {
            "action": "remove"
        }

    if "replace" in instruction:
        return {
            "action": "replace"
        }

    if "add" in instruction:
        return {
            "action": "add"
        }

    return {
        "action": "unknown"
    }