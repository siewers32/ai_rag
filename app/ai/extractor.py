from docling.document_converter import DocumentConverter, DoclingDocument
from ai.sitemap import get_sitemap_urls

converter = DocumentConverter()

def single_file_extract(f: str ) -> DoclingDocument:
    result = converter.convert(f)
    document = result.document
    return document

def multi_file_extract(url: str) -> list[DoclingDocument]:
    sitemap_urls = get_sitemap_urls(url)
    conv_results_iter = converter.convert_all(sitemap_urls)
    docs = []
    for result in conv_results_iter:
        if result.document:
            document = result.document
            docs.append(document)
    return docs

def to_markdown(doc: DoclingDocument, md_file: str) -> None:
    markdown_output = doc.export_to_markdown()
    with open(md_file, "w") as f:
        f.write(markdown_output)


if __name__ == "__main__":
    single_file_extract("some.pdf")
    multi_file_extract("https://edutorial.nl/sitemap.xml")