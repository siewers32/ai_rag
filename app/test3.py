from controllers.vector_controller import vector_controller
import asyncio

async def test_embed_and_store(doc):
    vc = vector_controller
    await vc.embed_and_store(doc)

# De 'main' functie die ook async is
async def main():
    await test_embed_and_store("./markdown/test.md")
if __name__ == "__main__":
    # Dit start de event loop en voert de main coroutine uit
    asyncio.run(main())
