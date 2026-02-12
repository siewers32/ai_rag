from docling.document_converter import DocumentConverter
from utils.sitemap import get_sitemap_urls

# source = "https://arxiv.org/pdf/2408.09869"  # file path or URL
converter = DocumentConverter()
# result = converter.convert(source)
# document = result.document
# markdown_output = document.export_to_markdown()
# json_output = document.export_to_dict()

# print(markdown_output)  # output: "### Docling Technical Report[...]"

txt_file = 'edutorial_text.md'

sitemap_urls = get_sitemap_urls("https://edutorial.nl/sitemap.xml")

conv_results_iter = converter.convert_all(sitemap_urls)

docs = []
for result in conv_results_iter:
    if result.document:
        document = result.document
        docs.append(document)

with open(txt_file, "w") as f:
    for doc in docs:
        txt = doc.export_to_markdown()
        f.write(f"{txt}\n")