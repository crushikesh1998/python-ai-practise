from google import genai

client = genai.Client()

# interaction = client.models.generate_content(
#     model="gemini-3.5-flash",
#     contents="Explain how AI works in a few words"
# )
# print(interaction.text)


# inngrade =['piazza','burger']
# print(','.join(inngrade))

def generate_recipe(ingradiants,cuisine, diet):
    '''
    Generate a recipe using ingredients provided.
    Cuisine can be "Italian","Mexican","Indian" ,"Any" etc.
    diet can be "vegan","vegetarian" etc
    '''
    prompt =f'''
    Generate one food receipe using these ingradients : {','.join(ingradiants)}
    Receipe should  not be more than 100 words
    cuisine :{cuisine}
    Diet :{diet}
    '''
    interaction = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
    )
    return interaction.text
    

recipe =generate_recipe(["Tomatoes","lentils","mushroom","onion"],"Mexican","vegan")

print(recipe)


recipe =generate_recipe(["Potato","beans","onion","garlic"],"indian","vegan")

print(recipe)