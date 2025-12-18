# OpenAI-APIKeyTester
Automatic OpenAI API key validator with rate-limit handling and reporting

# OpenAI API Key Validator

Python script to automatically validate multiple OpenAI API keys.

## 📋 Description

This script validates OpenAI API keys by making requests to the `/v1/models` API endpoint. For each key, it verifies:
- Whether the key is valid
- How many models are available
- Error handling (timeouts, rate limits, etc.)

## 🚀 Installation

### Requirements

- Python 3.6 or higher
- `requests` library

### Install dependencies

```bash
pip install requests
```

or if you use pip3:

```bash
pip3 install requests
```

## 💻 Usage

### Option 1: Use the keys included in the script

Simply run the script:

```bash
python validar_keys_openai.py
```

or

```bash
python3 validar_keys_openai.py
```

### Option 2: Use a file with your keys

1. Create a text file with your API keys (one per line):

```
sk-your-first-key-here
sk-your-second-key-here
sk-your-third-key-here
```

2. Run the script passing the file as an argument:

```bash
python validar_keys_openai.py my_keys.txt
```

### Example with included file

```bash
python validar_keys_openai.py keys_ejemplo.txt
```

## 📊 Script Output

The script displays:

1. **Real-time progress**: Shows each key being validated with its result
2. **Final summary**: Statistics of valid and invalid keys
3. **Results file**: Generates `resultados_validacion.txt` with all details

### Output example:

```
OpenAI API Key Validator
Date: 2024-12-18 10:30:00

Validating 50 API keys...
================================================================================

[1/50] Validating: sk-abcdef...ef12
✗ Invalid or expired key

[2/50] Validating: sk-123456...5678
✗ Invalid or expired key

...

================================================================================

VALIDATION SUMMARY

Total keys processed: 50
Valid keys: 2
Invalid keys: 48

Valid keys:
  • sk-abc123...xyz9 - 47 models
  • sk-def456...uvw8 - 45 models

================================================================================

Results saved to: resultados_validacion.txt
```

## ⚙️ Features

- ✅ Automatic validation of multiple keys
- ✅ Rate limit handling (with delays between requests)
- ✅ Connection error and timeout handling
- ✅ Colorized output for easy reading
- ✅ Results file generation
- ✅ Display number of available models per valid key

## 🔧 Customization

You can modify these parameters in the script:

```python
# Delay between requests (seconds) to avoid rate limits
delay = 0.5

# Request timeout (seconds)
timeout = 10
```

## ⚠️ Important Notes

1. **Rate Limits**: The script includes a 0.5-second delay between requests to avoid OpenAI API rate limits

2. **Example Keys**: The keys included in the script are examples and are NOT valid. Replace them with your own keys.

3. **Security**: Never share your real API keys publicly. This script is for personal/internal use.

4. **Privacy**: Keys are shown obfuscated in the output (first 10 and last 4 characters)

## 📝 Keys File Format

The file should contain one key per line:

```
sk-first-complete-key-here
sk-second-complete-key-here
sk-third-complete-key-here
```

- Blank lines are ignored
- Only lines starting with `sk-` are processed

## 🐛 Troubleshooting

### Error: ModuleNotFoundError: No module named 'requests'

Install the requests library:
```bash
pip install requests
```

### Error: Permission denied

Give execution permissions to the script:
```bash
chmod +x validar_keys_openai.py
```

### Rate Limit reached

If you see many rate limit errors, increase the delay:
```python
delay = 1.0  # Increase to 1 second
```

## 📄 License

This script is free to use for educational and testing purposes.

## 🤝 Contributions

Improvements are welcome! Some ideas:
- Export to CSV/JSON
- Parallel validation (careful with rate limits)
- Verify more endpoints
- Show limit/usage information

---

**Created with ❤️ to validate API keys efficiently**
