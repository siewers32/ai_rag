import lmstudio as lms

SERVER_API_HOST = "192.168.1.112:1234"
lms.configure_default_client(SERVER_API_HOST)

# Verbind met je lokale LM Studio server
model = lms.llm() 
print(dir(model))

# Tokenize tekst met het model dat op dit moment geladen is
tokens = model.tokenize("Hallo, dit is een test.")
t2 = model.count_tokens("Hallo, dit is een test.")
cl = model.get_context_length()
inf = model.get_info().to_dict()
conf = model.get_load_config().to_dict()
id = model.identifier

print(f"Token IDs: {tokens}")
print(f"Aantal tokens: {len(tokens)}")
print(f"Aantal tokens (via count_tokens): {t2}")
print(f"Context length: {cl}")
print(f"Model info: {inf}")
print(f"Model config: {conf}")
print(f"Model identifier: {id}")

