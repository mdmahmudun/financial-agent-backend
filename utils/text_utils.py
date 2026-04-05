def extract_text(output) -> str:
    """
    Safely extract real text from CrewOutput / agent outputs.
    """
    if output is None:
        return ""

    # CrewAI / similar frameworks
    for attr in ("raw", "output", "result", "final_output"):
        if hasattr(output, attr):
            value = getattr(output, attr)
            if isinstance(value, str) and value.strip():
                return value

    # Fallbacks
    if isinstance(output, dict):
        for v in output.values():
            if isinstance(v, str) and len(v.strip()) > 20:
                return v

    if isinstance(output, str):
        return output

    return str(output)
