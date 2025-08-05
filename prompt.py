def get_prompt(personality):

    with open('weekener-detail-style-v3.json', 'r') as file:
        style = file.read()


    prompt = f"""
    Create a 3D cartoon-style avatar of the person in the provided photo. Use the following style and personality to create the avatar.

    Style:
    {style}

    Personality:
    {personality}

    You while recieve a photo of a person and 2 mockup of a weekener.
    The mockup is for you to use as a reference and understand the body structure.
    The avatar should represent the person in the photo with their characteristics details.

    """

    return prompt