import asyncio
import edge_tts

VOICE = "fr-FR-HenriNeural"


async def synth_one(text, out, sem):
    async with sem:
        for attempt in range(3):
            try:
                tts = edge_tts.Communicate(text, VOICE)
                await tts.save(out)
                if await asyncio.to_thread(lambda: __import__("os").path.getsize(out)) > 1000:
                    return True
            except Exception as e:
                await asyncio.sleep(2 * (attempt + 1))
    return False


async def synth_many(jobs, concurrency=12):
    sem = asyncio.Semaphore(concurrency)
    tasks = [synth_one(t, o, sem) for t, o in jobs]
    results = await asyncio.gather(*tasks)
    return all(results)
