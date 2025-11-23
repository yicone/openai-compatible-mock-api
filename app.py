import time
import json
from flask import Flask, jsonify, request, Response, stream_with_context

app = Flask(__name__)

@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    data = request.json
    messages = data.get('messages', [])
    stream = data.get('stream', False)
    
    # Default content if no messages are provided
    content = "This is a mock response."
    
    # Get the content of the last message if available
    if messages:
        last_message = messages[-1]
        if 'content' in last_message:
            content = last_message['content']

    if stream:
        def generate():
            chunk_id = "chatcmpl-mockid"
            created = int(time.time())
            model = "gpt-3.5-turbo-mock"
            
            # Initial chunk with role
            yield f"data: {json.dumps({'id': chunk_id, 'object': 'chat.completion.chunk', 'created': created, 'model': model, 'choices': [{'index': 0, 'delta': {'role': 'assistant'}, 'finish_reason': None}]})}\n\n"
            
            # Stream content character by character (or word by word) to simulate typing
            # For simplicity, we'll just stream the whole content in a few chunks or just one if short, 
            # but let's do a simple split to show "streaming" effect if it were longer, 
            # or just send it all. Let's send it all in one go for the content delta for now to keep it simple but correct format.
            yield f"data: {json.dumps({'id': chunk_id, 'object': 'chat.completion.chunk', 'created': created, 'model': model, 'choices': [{'index': 0, 'delta': {'content': content}, 'finish_reason': None}]})}\n\n"
            
            # Final chunk with finish_reason
            yield f"data: {json.dumps({'id': chunk_id, 'object': 'chat.completion.chunk', 'created': created, 'model': model, 'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'stop'}]})}\n\n"
            yield "data: [DONE]\n\n"

        return Response(stream_with_context(generate()), mimetype='text/event-stream')

    return jsonify({
        "id": "chatcmpl-mockid",
        "object": "chat.completion",
        "created": 1677652288,
        "model": "gpt-3.5-turbo-mock",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": content
                },
                "finish_reason": "stop"
            }
        ],
        "usage": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0
        }
    }), 200

if __name__ == '__main__':
    app.run(port=5001)
