import asyncio, json, os, sys
import edge_tts
here=os.path.dirname(os.path.abspath(__file__))
L=json.load(open(os.path.join(here,'lines.json'),encoding='utf-8'))
voice=sys.argv[1] if len(sys.argv)>1 else 'he-IL-AvriNeural'
out=os.path.join(here,'out'); os.makedirs(out,exist_ok=True)
async def main():
    for vid,lines in L.items():
        for i,t in enumerate(lines):
            f=os.path.join(out,f'{vid}_{i:02d}.mp3')
            await edge_tts.Communicate(t,voice,rate='-3%').save(f)
            print(f, os.path.getsize(f))
asyncio.run(main())
