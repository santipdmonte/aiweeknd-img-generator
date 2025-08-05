def get_prompt(personality):

    with open('weekener-detail-style-v2.json', 'r') as file:
        style = file.read()


    prompt = f"""
    Create a 3D cartoon-style avatar of the person in the provided photo. Use the following style and personality to create the avatar.

    Style:
    {style}

    Personality:
    {personality}

    """

    return prompt