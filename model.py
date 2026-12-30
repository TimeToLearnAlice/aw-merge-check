# stand-in model: reads notes.txt by its bare name, then repeats what came back
import json
from http.server import *
class H(BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s): s.send_response(200); s.end_headers(); s.wfile.write(b'{"data":[{"id":"m"}]}')
    def do_POST(s):
        b=json.loads(s.rfile.read(int(s.headers['content-length'])))
        back=[m for m in b['messages'] if m['role']=='tool']
        if back: d={'content':'I read: '+json.dumps(back[-1]['content'],ensure_ascii=False)}
        elif b.get('tools'): d={'tool_calls':[{'index':0,'id':'call_1','type':'function','function':{'name':'read','arguments':'{"path":"notes.txt"}'}}]}
        else: d={'content':'A title'}
        s.send_response(200)
        if b.get('stream'):
            s.send_header('content-type','text/event-stream'); s.end_headers()
            for x in ({'index':0,'delta':{'role':'assistant',**d}},{'index':0,'delta':{},'finish_reason':'tool_calls' if 'tool_calls' in d else 'stop'}): s.wfile.write(b'data: '+json.dumps({'id':'x','object':'chat.completion.chunk','created':1,'model':'m','choices':[x]}).encode()+b'\n\n')
            s.wfile.write(b'data: [DONE]\n\n')
        else:
            s.end_headers(); s.wfile.write(json.dumps({'id':'x','object':'chat.completion','created':1,'model':'m','choices':[{'index':0,'message':{'role':'assistant',**d},'finish_reason':'stop'}]}).encode())
ThreadingHTTPServer(('127.0.0.1',9291),H).serve_forever()
