import tomllib
from controllers.vector_controller import vector_controller as vc


with open("config.toml", "rb") as f:
    config = tomllib.load(f)

vc.embed_and_store("test.md")

# client = OpenAI(base_url=config["openai"]["url"], api_key=config["openai"]["api_key"])


# Zet om naar vector
# def get_embedding(text, model="text-embedding-nomic-embed-text-v1.5@f16"):
#    text = text.replace("\n", " ")
#    return client.embeddings.create(input=[text], model=model).data[0].embedding



# print(get_embedding("Once upon a time, there was a cat."))
