"""Contact sheet: mcpframes.py out.png t1 t2 ... (renders the main comp at those seconds)"""
import subprocess,sys,json,os
out=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
E='/Applications/EffectCraft.app/Contents/MacOS/effectcraft-cli'
req=[{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"qa","version":"1"}}},{"jsonrpc":"2.0","method":"notifications/initialized"},
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"render_frame","arguments":{"comp":"LAUNCH VIDEO","times":ts,"columns":4,"max_side":640,"path":os.path.abspath(out),"inline":False}}}]
r=subprocess.run([E,'mcp','--headless','--project',os.path.abspath('Launch video.ecproj'),'--automation-read-root',os.getcwd(),'--automation-write-root',os.getcwd()],input='\n'.join(map(json.dumps,req))+'\n',capture_output=True,text=True)
print(r.stdout[:200] if not os.path.exists(out) else 'ok', r.stdout[-900:-300] if not os.path.exists(out) else '')
