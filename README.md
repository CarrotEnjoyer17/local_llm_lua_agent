# About the project

## Description

This is local llm model manager for generating and validating Lua code. This model provides simple GUI and core model choosing functions.
The main advantage of service is that it is not using foreign APIs, generation is being performed locally, providing confidentiality for sensitive information and code.

## Context

Context is being stored in `data` folder in `chat.db` file, it contains user's and model's messages, allowing agent to remember all of generations cycle.
Context stays after finishing the session, so you may not be awared of losing previous dialogues. Note, that "clear history" button resets context without any confirmation!

## Validation

Before giving a response, model performing validation cycle, including: syntax, safety leaks, matching user prompt conditions, etc.
A maximum of three validation cycles provided. Each of them will be described in agent's output with code, including every useful information about raised errors. The main part of output is first clause `Success`, which describes if model came up with decent solution for user's task.

## Congfigurable features

- Files support: app supports uyploading and analizing files, that can be interperted as text, for example: `.txt`, `.py`, `.lua`, `.cpp`, etc.
- Core model variants: deepseek-coder and qwen-coder available in curent version and may be choosed, using GUI models menu
- Model mode: you can choose from fast and longer thinking model, using GUI marker
- Deleting the context: you can delete previous dialogue context by simply pressing matching button

---

# Environment initiallization

    Note: following instructions may be used only on Red Hat - based Linux distributives (or ones, using dnf packet manager)

## Installing OLLAMA
```bash
sudo curl -fsSL https://ollama.com/install.sh | sh
ollama --version
sudo ollama pull qwen2.5-coder:7b-instruct-q4_K_M
sudo ollama pull deepseek-coder:6.7b-instruct-q4_K_M
```

## Installing LUA
```bash
sudo dnf install lua
```

## Installing python packages
```bash
sudo pip install -r requirements.txt
```

## Launching GUI
```bash
uv run window
```

---

# Dev notes

## Stack

1. Main model:
- Ollama
- Deepseek and Qwen coder models

2. GUI:
- PyQt python library

3. Context and models orchestration:
- LiteSQL db
- Python programming language
