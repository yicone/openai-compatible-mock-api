# OpenAI Compatible Mock API

A lightweight Flask-based mock server that mimics the OpenAI Chat Completions API. It echoes back the last user message and supports both standard and streaming (SSE) responses.

## Features

- **Endpoint**: `/v1/chat/completions`
- **Behavior**: Echoes the content of the last message in the `messages` array.
- **Streaming**: Supports `stream=True` for Server-Sent Events (SSE).
- **Port**: Runs on port `5001` by default.

## Prerequisites

- Python 3.x
- Flask

## Installation

```bash
pip install flask
```

## Usage

Start the server:

```bash
python3 app.py
```

The server will start at `http://127.0.0.1:5001`.

## API Examples

### Standard Request

```bash
curl -X POST http://127.0.0.1:5001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### Streaming Request

```bash
curl -N -X POST http://127.0.0.1:5001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo",
    "stream": true,
    "messages": [{"role": "user", "content": "Hello streaming!"}]
  }'
```
